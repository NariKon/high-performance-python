import time

def calculate_z_serial_pure_python(maxiter: int, zs: list[complex], cs: list[complex]) -> list[int]:
    """
    Calculate the escape time for each complex coordinate using a serial loop.

    Parameters
    ----------
    maxiter : int
        The maximum number of iterations to perform per point. 
    zs : list[complex]
        A list of starting complex coordinates (the grid points).
    cs : list[complex]
        A list of complex parameters (constants) corresponding to 
        each point in `zs`. 

    Returns
    -------
    list[int]
        A list of iteration counts (escape times) for each coordinate. 
        Values range from 0 to `maxiter`.

    Notes
    -----
    This implementation uses a pure Python loop and a divergence 
    threshold (bailout value) of 2.0. Because the magnitude $|z|$ is 
    calculated as $\sqrt{x^2 + y^2}$, the condition `abs(z) < 2` is 
    mathematically equivalent to $x^2 + y^2 < 4$.
    """
    output = [0] * len(zs)
    for i in range(len(zs)):
        n = 0
        z = zs[i]
        c = cs[i]
        while abs(z) < 2 and n < maxiter:
            z = z * z + c
            n += 1
        output[i] = n
    return output


def calc_pure_python(desired_width: int, max_iterations: int, c: complex = -0.62772-0.42193j) -> list[int]:
    """Create a grid of complex coordinates and compute the Julia set.

    Parameters
    ----------
    desired_width : int
        The number of pixels along the x and y axes. This determines the 
        resolution of the resulting coordinate grid.
    max_iterations : int
        The maximum number of iterations to perform for each point before 
        deciding if it has escaped to infinity.
    c : complex, optional
        The complex constant parameter for the Julia set equation 
        f(z) = z^2 + c, by default -0.62772-0.42193j

    Returns
    -------
    list[complex]
        A list of integers where each value represents the number of 
        iterations performed before the coordinate's magnitude exceeded 
        the divergence threshold (or reached `max_iterations`).

    Notes
    -----
    The coordinate system is fixed to a bounding box from -1.8 to 1.8 
    on both the real and imaginary axes.
    """
    x1, x2, y1, y2 = -1.8, 1.8, -1.8, 1.8

    x_step = (x2 - x1) / desired_width
    y_step = (y1 - y2) / desired_width
    x = []
    y = []
    ycoord = y2
    while ycoord > y1:
        y.append(ycoord)
        ycoord += y_step
    
    xcoord = x1
    while xcoord < x2:
        x.append(xcoord)
        xcoord += x_step
    
    zs = []
    cs = []
    for ycoord in y:
        for xcoord in x:
            zs.append(complex(xcoord, ycoord))
            cs.append(c)
    
    print(f"Length of x: {len(x)}")
    print(f"Total elements: {len(zs)}")
    t1 = time.time()
    output = calculate_z_serial_pure_python(max_iterations, zs, cs)
    t2 = time.time()
    print(f"{calculate_z_serial_pure_python.__name__} took {t2 - t1} seconds")

    return output


if __name__ == "__main__":
    calc_pure_python(1000, 300)