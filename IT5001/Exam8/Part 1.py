def dial_i(start,seq):

    result = start
    for item in seq:

        if item[0] == 'CCW':

            result += 360 - item[1]

        elif item[0] == 'CW':

            result += item[1]


    return result%360

def dial_r(start,seq):


    if len(seq) == 0:

        return start%360

    else:

        item = seq[0]
        result = start

        if item[0] == 'CCW':

            result += 360 - item[1]

            return dial_r(result,seq[1:])

        elif item[0] == 'CW':

            result += item[1]

            return dial_r(result, seq[1:])
