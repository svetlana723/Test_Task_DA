from math import sqrt

def pearson_correlation(x, y):
    n = len(x)
    
    x_mean = sum(x) / n
    y_mean = sum(y) / n
    
    x_dev = [xi - x_mean for xi in x]
    y_dev = [yi - y_mean for yi in y]

    s_xy = sum(xd * yd for xd, yd in zip(x_dev, y_dev))
    s_xx = sum(xd ** 2 for xd in x_dev)
    s_yy = sum(yd ** 2 for yd in y_dev)
    
    if s_xx == 0 or s_yy == 0:
        return 0
    
    r = s_xy / sqrt(s_xx * s_yy)
    
    return r

def main():
    x = [1,1,2,2,2,2,3,3,3,4]
    y = [85,88,79,81,84,65,67,58,76,49]

    print(round(pearson_correlation(x, y), 2))

if __name__ == '__main__':
    main()
