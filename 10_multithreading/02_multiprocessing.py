from multiprocessing import Pool

def f(n):
    return n*n

if __name__ == '__main__':
    with Pool(1) as p:
        print(p.map(f, [1, 2, 3]))
