# Appendix C – Mathematical notation

| Symbol | Meaning and scope |
|---|---|
| $X$ | Input matrix of a transformer block, with one row per input position. In C.2, each position represents a patch. In the worked example, $X$ has two rows and two features. |
| $W$ | Shared patch projection in C.2, with dimensions $4\times2$ in the worked example. |
| $P$, $PW$ | In C.2 each row of $P$ contains one flattened patch. Adding position vectors to $PW$ gives $X$. |
| $B,T$ | In C.6 the rows of $B$ represent image positions and the rows of $T$ represent text positions. The image provides the queries. |
| $W_Q,W_K,W_V$ | Projection weights as in Chapter 3. In self-attention, $Q=XW_Q$, $K=XW_K$, and $V=XW_V$ all derive from the same $X$. In cross-attention, the queries come from one sequence and the keys and values from another. |
| $Q,K,V$ | Queries, keys, and values. $Q$ and $K$ have the same feature dimension $d_k$ per head. In cross-attention, their row counts may differ. $K$ and $V$ share the same source positions. |
| $\mu,\sigma,\varepsilon$ | In the VAE, the mean, standard deviation, and a standard normal random draw for each latent coordinate. In the diffusion formula, $\varepsilon$ denotes the added noise. |
| $z$ | Local symbol for a latent value or code. In the flow demo it represents a single coordinate. Chapter 3 uses uppercase $Z$ for the attention output matrix. |
| $G,D$ | Generator and discriminator in a GAN. |
| $x_0,x_t,\bar\alpha_t,t$ | Original value, noisy value, cumulative product of the signal factors in the DDPM noise schedule, and discrete time step. In the flow demo, $t$ denotes continuous time on $[0,1]$. |
| $\Delta t,v$ | Time step and velocity in the worked example of Euler’s method. |
