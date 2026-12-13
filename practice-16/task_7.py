safe_points = {(1, 1), (5, 5), (0, 3)}

agent_point = (2, 2)

min_dist = float("+inf")
min_point = ()

for point in safe_points:
    dist = abs(point[0] + agent_point[0]) + abs(point[1] + agent_point[1])

    if dist < min_dist:
        min_dist = dist
        min_point = point

print(min_point)
