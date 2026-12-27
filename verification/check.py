"""Finite checks for the preparation bounds. Run with Python 3.10+ and NumPy."""

from itertools import combinations

import numpy as np


def gaussian(rng, *shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def check_equal(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-11)


def exponential(matrix):
    """Scale to infinity norm <= 1/2, use a Taylor series, then square."""
    steps = int(np.ceil(np.log2(max(1.0, 2 * np.linalg.norm(matrix, np.inf)))))
    reduced = matrix / 2**steps
    eye = np.eye(len(matrix))
    result = eye
    for order in range(18, 0, -1):
        result = eye + reduced @ result / order
    for _ in range(steps):
        result = result @ result
    return result


def dissipator(jumps):
    """Matrix acting on the row-major flattening of a system operator."""
    eye = np.eye(len(jumps[0]))
    loss = sum(j.conj().T @ j for j in jumps)
    gain = sum(np.kron(j, j.conj()) for j in jumps)
    return gain - (np.kron(loss, eye) + np.kron(eye, loss.T)) / 2


def hidden_pair():
    rng = np.random.default_rng(20261227)
    d, a, k, m, s = 9, 2, 3, 4, 2
    probes = []
    for _ in range(m):
        x = gaussian(rng, d * a, s)
        probes.append(x @ x.conj().T / np.linalg.norm(x)**2)
    check_equal([np.linalg.matrix_rank(rho) for rho in probes], [s] * m)
    marginals = sum(probes).reshape(d, a, d, a).trace(axis1=1, axis2=3)
    check_equal(np.linalg.matrix_rank(marginals), d)

    # Each reference block imposes one complex condition on the hidden moment.
    blocks = np.array(probes).reshape(m, d, a, d, a).transpose(0, 2, 4, 1, 3)
    blocks = blocks.reshape(m * a * a, d, d)
    tests = blocks[:, :k, k:].reshape(len(blocks), -1)
    check_equal(tests.shape[1] - np.linalg.matrix_rank(tests), 2)
    _, _, vh = np.linalg.svd(tests, full_matrices=True)
    hidden = vh[-1].conj().reshape(k, d - k).T
    left, h, right = np.linalg.svd(hidden, full_matrices=False)
    h = h / h[0]
    v = np.pad(right.conj().T, ((0, d - k), (0, 0)))
    w = np.pad(left, ((k, 0), (0, 0)))
    alpha = np.sqrt(1 + np.sqrt(1 - h**2))
    beta = h / alpha

    def generator(sign):
        return dissipator([
            alpha[j] * np.outer(v[:, 0], v[:, j].conj())
            + sign * beta[j] * np.outer(w[:, 0], w[:, j].conj())
            for j in range(k)
        ])

    plus, minus = generator(1), generator(-1)
    psi = (v[:, 0] + w[:, 0]) / np.sqrt(2)
    extra = np.outer(psi, psi.conj()).reshape(-1)
    for time in (None, 0.1, 1.0, 3.0):
        if time is None:
            difference = plus - minus
            prediction = 1.0
        else:
            difference = exponential(time * plus) - exponential(time * minus)
            prediction = -np.expm1(-2 * time) / 2
        response = difference @ blocks.reshape(len(blocks), -1).T
        check_equal(response, 0)
        separation = np.linalg.norm((difference @ extra).reshape(d, d), 'nuc') / 2
        check_equal(separation, prediction)
        label = 'slope' if time is None else f't={time:g}'
        print(f'{label:5s}   max block error {np.max(np.abs(response)):.2e}'
              f'   extra probe contrast {separation:.9f}')


def compression():
    rng = np.random.default_rng(119)
    d, b = 8, 7
    y = gaussian(rng, d)
    p = np.outer(y, y.conj()) / np.vdot(y, y)
    jumps = gaussian(rng, 3, d, d) / np.sqrt(d)
    drift = gaussian(rng, d, d)
    hamiltonian = (drift + drift.conj().T) / 2
    drift = -1j * hamiltonian - sum(j.conj().T @ j for j in jumps) / 2
    effect = drift.conj().T @ p + p @ drift + sum(j.conj().T @ p @ j for j in jumps)

    def read(arrays):
        # Normalize each physical input and restore its known scale after readout.
        width = arrays.shape[-1]
        states = arrays.reshape(len(arrays), d * width).T
        scale = np.linalg.norm(states)**2
        rho = states @ states.conj().T / scale
        op = np.kron(drift, np.eye(width))
        slope = op @ rho + rho @ op.conj().T
        for jump in jumps:
            op = np.kron(jump, np.eye(width))
            slope += op @ rho @ op.conj().T
        reduced = np.einsum('ij,jaib->ab', p, slope.reshape(d, width, d, width))
        return scale * reduced.T

    arrays = gaussian(rng, 3, d, b)
    g = arrays.reshape(-1, b).conj().T
    check_equal(read(arrays), g @ np.kron(np.eye(len(arrays)), effect) @ g.conj().T)

    # Emulate a seven-column pure probe with references of width four or one.
    x = arrays[0]
    full = read(x[None])
    split = np.zeros_like(full)
    groups = [np.arange(i, min(i + 2, b)) for i in range(0, b, 2)]
    for first, second in combinations(groups, 2):
        indices = np.concatenate([first, second])
        split[np.ix_(indices, indices)] = read(x[:, indices][None])
    check_equal(split, full)

    def scalar(z):
        return read(z[None, :, None])[0, 0].real

    polarized = np.diag([scalar(z) for z in x.T]).astype(complex)
    for i, j in combinations(range(b), 2):
        u, v = x[:, i], x[:, j]
        offset = polarized[i, i] + polarized[j, j]
        value = (scalar(u + v) - offset - 1j * (scalar(u + 1j * v) - offset)) / 2
        polarized[i, j], polarized[j, i] = value, value.conj()
    check_equal(polarized, full)
    print('Mixed compression, pairwise splitting and scalar polarization passed')


def at_least(value, bound):
    if not value >= bound - 1e-9:
        raise AssertionError((value, bound))


def weighted_frames():
    rng = np.random.default_rng(832)
    for k, t in ((1, 1), (2, 1), (2, 2), (3, 2)):
        d = 5 * k + 1  # Two full positive blocks and one more direction.
        width = t * d

        def basis(rows, cols):
            return np.linalg.qr(gaussian(rng, rows, cols))[0]

        # Two frame types stand for 1,999,999 near-isometries and one
        # rank-deficient contraction. Repeated arrays need only one SVD.
        weights = np.array([1 - 5e-7, 5e-7])
        scales = [np.linspace(0.9995, 1.0005, width), np.arange(width) % 2]
        frames = [(basis(width + 2, width) * z) @ basis(width, width) for z in scales]
        vectors = basis(d, d)
        negative = vectors[:, :k]
        positive = vectors[:, k:]
        for span in (0, 2, 8):
            pos = np.geomspace(1, 10.0**(-span), d - k)
            pos[1] = pos[0]
            neg = -np.geomspace(1, 10.0**(-span), k)
            spectrum = np.concatenate((neg, pos))
            matrix = (vectors * spectrum) @ vectors.conj().T
            signed = np.tile(spectrum[:3*k], t)
            magnitude = np.abs(signed)
            total = magnitude.sum()
            levels = np.unique(magnitude)
            counts = np.zeros_like(levels)
            energy = tail = mass = error = replacement = 0.0
            for weight, g in zip(weights, frames):
                # Compare the full matrix with the projection away from the
                # negative image. The final positive block may be short.
                output = g @ np.kron(np.eye(t), matrix) @ g.conj().T
                energy += weight * np.linalg.norm(output, 'nuc') / t
                q = np.linalg.qr(g @ np.kron(np.eye(t), negative))[0]
                image = g @ np.kron(np.eye(t), positive)
                projected = image - q @ (q.conj().T @ image)
                surviving = np.linalg.norm(projected * np.sqrt(np.tile(pos, t)))**2
                at_least(np.linalg.norm(output, 'nuc'), surviving)
                tail += weight * surviving / t

                # Integrate the threshold count on the leading signed part.
                b = g @ np.kron(np.eye(t), vectors[:, :3*k])
                weighted = b * magnitude
                left, values, right = np.linalg.svd(weighted, full_matrices=False)
                counts += weight * (values[:, None] >= 0.99 * levels).sum(axis=0)
                polar = left @ right
                check_equal(polar.conj().T @ polar, np.eye(len(signed)))
                check_equal(np.trace(polar.conj().T @ weighted).real, values.sum())
                cost = np.linalg.norm((b - polar) * np.sqrt(magnitude))**2
                check_equal(cost, np.linalg.norm(b * np.sqrt(magnitude))**2
                            + total - 2 * values.sum())
                actual = (b * signed) @ b.conj().T
                ideal = (polar * signed) @ polar.conj().T
                check_equal(np.linalg.norm(ideal, 'nuc'), total)
                mass += weight * values.sum()
                error += weight * cost
                replacement += weight * np.linalg.norm(actual - ideal, 'nuc')

            # The decreasing count on each interval is bounded below by
            # its value at the right endpoint, including repeated weights.
            required = (magnitude[:, None] >= levels).sum(axis=0)
            at_least(np.min(counts - 0.99 * required), 0)
            integral = 0.99 * np.diff(np.r_[0, levels]) @ counts
            at_least(mass, integral)
            at_least(integral, 0.99**2 * total)
            at_least(0.05 * total, error)
            at_least(total / 2, replacement)
            at_least(tail, 0.4 * pos[2*k:].sum())
            at_least(energy, np.abs(spectrum).sum() / 10)
            at_least(1.01 * np.abs(spectrum).sum(), energy)
    print('12 weighted polar, threshold and positive-tail tests passed')


if __name__ == '__main__':
    hidden_pair()
    compression()
    weighted_frames()
