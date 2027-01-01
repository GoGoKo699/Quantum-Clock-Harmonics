from fractions import Fraction as F
from itertools import product
from math import exp, pi, sqrt


def main():
    strings = list(product(range(2),repeat=2))
    def rho(x,y):
        return F(1,4)*F(1,2)**sum(a!=b for a,b in zip(x,y))
    # Trace against (I+SWAP)/2.
    weight = sum((rho(x,x)+rho(x,x[::-1]))/2 for x in strings)
    assert weight == F(13,16)
    assert rho((0,0),(1,1))/weight == F(1,13)
    for c in (0.4,0.75,1.5):
        def folded(x):
            return sum(sqrt(2/pi)*exp(-2*(x+2*h*c)**2) for h in range(-18,19))
        grid = [c*(i+0.5)/500 for i in range(500)]
        area = c*sum(sqrt(folded(x)*folded(x+c)) for x in grid)/500
        assert exp(-c*c/2)/2 < area <= 0.5+1e-12
    print("Spin projection and three harmonic comparisons verified")


if __name__ == "__main__":
    main()
