def checkered_flag(r,c,s):

    result = []

    for i in range(r):

        zeros = [' ']*c
        result.append(zeros)

    for i in range(0,r,2*s):

        for j in range(0,c,2*s):

            for k in range(s):

                for l in range(s):

                    if i+k < r and j + l < c:

                        result[i+k][j+l] = '#'

                    if i+k +s < r and j + l + s < c:

                        result[i+k+s][j+l+s] = '#'

                             

    return result

def black_area(r,c,s):

    x = r%(s)
    y = c%(s)

    if x == 0:
        x = s

    if y == 0:
        y = s

    bottom_exterior = (c + s - y) // s
    right_exterior = (r + s - x) // s
    
    bottom_interior = bottom_exterior - 1
    right_interior = right_exterior - 1

    totalArea = 0

    if bottom_interior*right_interior % 2 == 1:

        totalArea += ((bottom_interior*right_interior) // 2)*s*s + s*s

    else:

        totalArea += ((bottom_interior*right_interior) // 2)*s*s

    if bottom_exterior*right_exterior % 2 == 1:

        totalArea += x*y
        totalArea += x*s*(bottom_exterior //2)
        totalArea += y*s*(right_exterior //2)

    else:

        totalArea += x*s*(bottom_exterior //2)
        totalArea += y*s*(right_exterior //2)


    return totalArea
