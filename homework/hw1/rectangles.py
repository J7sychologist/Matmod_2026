def left_rect(f, a, b, n):
    h = (b - a)/n
    sm = 0
    for i in range(n):
        sm += f(a + i*h)
    return h*sm

def right_rect(f, a, b, n):
    h = (b - a)/n
    sm = 0
    for i in range(1, n+1):
        sm += f(a + i*h)
    return h*sm

def mid_rect(f, a, b, n):
    h = (b - a)/n
    sm = 0
    for i in range(n):
        sm += f(a + (i + 0.5)*h)
    return h*sm
