import numpy as np

def generate_sphere(radius=1000, lat_segments=90, lon_segments=180):
    vertices = []
    indices = []

    for i in range(lat_segments + 1):
        theta = np.pi * i / lat_segments
        sin_theta = np.sin(theta)
        cos_theta = np.cos(theta)

        for j in range(lon_segments + 1):
            phi = 2 * np.pi * j / lon_segments
            sin_phi = np.sin(phi)
            cos_phi = np.cos(phi)

            x = radius * sin_theta * cos_phi
            y = radius * cos_theta
            z = radius * sin_theta * sin_phi

            nx, ny, nz = x / radius, y / radius, z / radius

            r, g, b = 1.0, 1.0, 1.0  # couleur blanche
            u = j / lon_segments
            v = i / lat_segments

            vertices.append([x, y, z, nx, ny, nz, r, g, b, u, v])

    for i in range(lat_segments):
        for j in range(lon_segments):
            a = i * (lon_segments + 1) + j
            b = a + lon_segments + 1

            indices.append([a, a + 1, b])
            indices.append([a + 1, b + 1, b])

    return {
        'interlaced': np.array(vertices, dtype=np.float32),
        'faces': np.array(indices, dtype=np.uint32)
    }

sphere = generate_sphere()
sommets_sphere = sphere['interlaced']
index_sphere = sphere['faces']