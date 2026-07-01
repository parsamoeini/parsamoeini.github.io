+++
date = '2026-06-23T17:01:24+01:00'
draft = false
title = 'Exceptional Points'
+++




## Introduction




Exceptional points are the degeneracies of the non-Hermitian Hamiltonians[1].


## Defectiveness of the matrix


## Sensetivity at an EP

### Example
Assuming we have two loop systems that are mapped to the tight-binding model as depicted in Fig. 1. Fig. 1(a) shows a Hermitian system where each hopping is reciprocal, and Fig. 1(b) depicts the non-Hermitian counterpart. As we know, the non-reciprocity also creates non-Hermiticity.

<figure style="display: block; margin-left: auto; margin-right: auto; width: 800px; max-width: 100%;">
  <img src="figure1.jpg" alt="Alt text" style="width: 100%; height: auto;">
  <figcaption>Fig. 1: (a) Hermitian loop four site system (b) non-Hermitian loop four site system.</figcaption>
</figure>


Let's write their corresponding Hamiltonians and call them $H_{a}$ and $H_{b}$.

$$
H_{a} = \begin{pmatrix} 0 & t & 0 & t \cr t & 0 & t & 0 \cr 0 & t & 0 & t \cr t & 0 & t & 0 \end{pmatrix}  \tag{1}
$$

and 
$$
H_{b} = \begin{pmatrix} 0 & \color{red} t & 0 & t \cr \color{red} 0 & 0 & t & 0 \cr 0 & t & 0 & t \cr t & 0 & t & 0 \end{pmatrix}.  \tag{2}
$$

As it can be seen, the only difference is that the $ H_{b_{21}}$ element is zero which makes the Hamiltonian non-Hermitian.


{{< nh-sweep "/data/nh_sweep_hermitian.json" >}}

{{< nh-sweep "/data/nh_sweep_nonhermitian.json" >}}


<!-- ![Alt text](figure1.jpg) -->



## Higher order poles in the Green's function


## A door from real to complex plane?


---


## References
[1].

