import math
sqrt = math.sqrt


def distance(x, y):
    return sqrt(x**2 + y**2)

def dot_product(v, w):
    return sum(v_i * w_i for v_i, w_i in zip(v, w))


a = [0.4, 0.3]
print(distance(a[0], a[1]))
b = [-0.15, 0.2]
print(distance(b[0], b[1]))


a_dot_b = dot_product(a, b)
print(a_dot_b)
#theta = 0

cos_theta = a_dot_b / (distance(a[0], a[1]) * distance(b[0], b[1]))
theta = math.acos(cos_theta)
print(theta)