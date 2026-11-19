"""Hyperfine and Zeeman slopes from fixed mF blocks, Low et al. constants (MHz,G)."""
import numpy as np


def hyperfine(dot, j):
    i = 1.5
    if j == 0.5:
        return 4018.8708338 * dot
    k = i*(i+1)*j*(j+1)
    quad = (3*dot**2 + 1.5*dot - k)/(2*i*(2*i-1)*j*(2*j-1))
    octu = (10*dot**3 + 20*dot**2 + 2*dot*(i*(i+1)+j*(j+1)+3-3*k) - 5*k)/(i*(i-1)*(2*i-1)*j*(j-1)*(2*j-1))
    return -12.0297241*dot + 59.519566*quad - 0.00004173*octu


def slopes(j, m, field):
    # In a fixed m block the F states are nondegenerate and their energy
    # order continues adiabatically. Determine the order analytically at B=0.
    i = 1.5
    mi = np.array([x for x in np.arange(-i,i+1) if abs(m-x)<=j])
    mj = m-mi
    dot = np.diag(mi*mj)
    for idx, (x,y) in enumerate(zip(mi[:-1],mj[:-1])):
        offdiag = np.sqrt((i*(i+1)-x*(x+1))*(j*(j+1)-y*(y-1)))/2
        dot[idx,idx+1] = dot[idx+1,idx] = offdiag
    vals, basis = np.linalg.eigh(dot)
    h0 = (basis*hyperfine(vals,j)) @ basis.T
    ell = 0 if j == 0.5 else 2
    gj = 1+(2.002319-1)*(j*(j+1)+0.5*1.5-ell*(ell+1))/(2*j*(j+1))
    gi = 0.624867*0.510998950/938.272088
    zeeman = (9.274010078/6.62607015)*(gj*mj+gi*mi)
    eigenvalues, vectors = np.linalg.eigh(h0+field*np.diag(zeeman))
    fvals = np.arange(max(abs(i-j),abs(m)), i+j+1)
    at_zero = hyperfine((fvals*(fvals+1)-i*(i+1)-j*(j+1))/2,j)
    derivative = (vectors**2).T @ zeeman
    return {int(F):(float(e),float(k)) for F,e,k in zip(fvals[np.argsort(at_zero)],eigenvalues,derivative)}


def transition(label,field):
    ms, f, md = label
    ed,kd = slopes(2.5,md,field)[f]
    es,ks = slopes(0.5,ms,field)[2]
    return ed-es,kd-ks

