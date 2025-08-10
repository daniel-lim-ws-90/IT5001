def plinko_i(seq,b,m,s):

    n = len(seq)
    big = b
    med = m
    small = s
    customer = 0

    for i in range(n):

        if big == 0:
            return customer
        if med == 0:
            return customer
        if small == 0:
            return customer

        if seq[i] == 0:
            big -=1
            customer += 1

        if seq[i] == 1:
            med -= 1
            customer += 1

        if seq [i] == 2:
            small -= 1
            customer += 1

    return customer

def plinko_r_helper(seq,b,m,s, count):

    if len(seq) == 0:

        return count

    if b == 0:

        return count

    if m == 0:

        return count

    if b == 0:

        return count

    if s == 0:

        return count

    check = seq[0]
    customer = count

    if check == 0:

        customer += 1
        
        return plinko_r_helper(seq[1:],b-1,m,s, customer)

    if check == 1:

        customer += 1
        
        return plinko_r_helper(seq[1:],b,m-1,s, customer)

    if check == 2:

        customer += 1
        
        return plinko_r_helper(seq[1:],b,m,s-1, customer)

def plinko_r(seq,b,m,s):

    seq_list = list(seq)
    return plinko_r_helper(seq_list,b,m,s, 0)

def plinko_general_helper(seq, prize, count):

    n = len(prize)
    
    if len(seq) == 0:

        return count

    for i in range(n):

        if prize[i] == 0:

            return count

    check = seq[0]
    customer = count

    for i in range(n):

        if check == i:

            customer += 1
            prize[i] -= 1
        
            return plinko_general_helper(seq[1:], prize, customer)

def plinko_general(seq, prize):
    seq_list = list(seq)
    prize_list = list(prize)
    return plinko_general_helper(seq_list, prize_list, 0)
        
        
