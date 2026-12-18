# Mathematical notation for Appendix B

**Convention from Chapters 3 and 4.** In text models, the vectors for individual positions occupy **rows** of the input matrix $X$. If a vector is introduced as a column, $\mathbf{x}_i^{\mathsf T}$ denotes its row form. The local formulas in B.1, B.2, and B.5 already define $x$ or $x_t$ as rows, so no further transpose is needed. In the GPT-2 block in Chapter 4, $X$ denotes the input, $H$ the intermediate result after the first residual addition, and $Y$ the block output. In B.1 and B.2, $H(a)$ is a locally defined threshold function.

| Symbol | Meaning and shape |
|---|---|
| $n$, $i,j$, $d_{\mathrm{model}}$ | Number of token positions, position indices, and feature width of the model stream. In attention, $i$ denotes the target and $j$ the contributing position. |
| $X$, $X_{\mathrm{enc}},X_{\mathrm{dec}}$ | For text, $X\in\mathbb R^{n\times d_{\mathrm{model}}}$. In cross-attention, the two position counts are independent. In this example the matrices have the same number of columns. For images in B.3, $X$ is an array of shape height × width × input channels. |
| $W_Q,W_K,W_V$ | Learned projections for each head. $W_Q,W_K\in\mathbb R^{d_{\mathrm{model}}\times d_k}$ and $W_V\in\mathbb R^{d_{\mathrm{model}}\times d_v}$. Queries and keys have the same width $d_k$. Each value has width $d_v$. |
| $Q,K,V$ | Query, key, and value vectors arranged in rows. In self-attention, all three come from $X$. In cross-attention, $Q$ comes from the target side and $K,V$ from the source side. |
| $S,M,A,Z$ | Scaled attention logits $S=QK^{\mathsf T}/\sqrt{d_k}$, additive mask $M$, weights $A=\operatorname{softmax}_{\mathrm{rows}}(S+M)$, and context matrix $Z=AV$. The shape of $S,M,A$ is target positions × contributing positions. The shape of $Z$ is target positions × $d_v$. Each valid row contains at least one permitted entry. |
| $s_{i-1},h_j,W_s,W_h,w_a$ | In B.6, two state rows from the decoder and encoder, two projections to a common intermediate width $m$, and an output column of height $m$. The additive attention score is a scalar. |
| $W_O$ | Output projection. When the outputs of several heads are concatenated, the input width of $W_O$ is the sum of their value widths. The output width is $d_{\mathrm{model}}$. |
| $d,m,d_{\mathrm{out}}$ | Input width, hidden layer or state width, and output width. The numerical values depend on the example. |
| $W,W_1,W_2,b,b_1,b_2,\phi,H(a),\hat y$ | In B.1 and B.2, weights, additive parameters (biases), elementwise activation, hard threshold, and XOR decision. In this example $h_1,h_2$ are scalar intermediate results. |
| $w_{ij}=(W_1)_{ij}$ | Input weights of the hidden MLP layer in B.2. Row $i$ identifies the input and column $j$ the neuron. |
| $z,h,y,\hat y$ | In B.1, $z$ is the weighted sum including the bias. In B.2, $h=(h_1,h_2)$ is the activated hidden layer row. The shapes of $W_1$ and $W_2$ are $2\times2$ and $2\times1$, respectively. In the XOR example, $\hat y$ is the binary output. In the general MLP, $y$ is the output before any classification threshold is applied. |
| $w_1,w_2,\eta$ | Individual weights in the column $W$ for the two-input neuron and learning rate for the illustrated perceptron update. |
| $H_{\mathrm{img}},W_{\mathrm{img}},c_{\mathrm{in}},c_{\mathrm{out}},k_h,k_w$ | Image height, image width, channel counts, and spatial filter dimensions in B.3. Here $i,j$ are image indices, $a,v$ are local offsets, and $c,o$ are the input and output channel indices. The filter parameters are $W_{a,v,c,o}$ and $b_o$. |
| $F(X),Y$ | In B.4, the residual branch and the output $Y=X+F(X)$ of the same shape. |
| $t,x_t,h_t,W_x,W_h$ | Sequence position, input and hidden state rows, and input and recurrent weight matrices. The index $t$ counts positions rather than optimization steps. To save space, the offline SSM animation uses $h_t$ for its *scalar* example state, corresponding to $s_t$ in the text when $m=1$. |
| $c_t,\tilde c_t,f_t,i_t,o_t,\tilde h_t,z_t,r_t$ | LSTM cell state, cell candidate, and forget, input, and output gates. GRU state candidate and update and reset gates. In B.5 each is a row of width $m$. |
| $\sigma,\tanh,\odot$ | Sigmoid, hyperbolic tangent, and elementwise multiplication. In B.5 the functions act componentwise. |
| $e,k,W_{\mathrm{route}},\mathcal E_i,g_{ij},\mathrm{FFN}_j$ | In B.8, total number of experts, number selected, router projection, index set of selected experts, scalar mixing weight, and expert network. Here $k$ is distinct from $d_k$. |
| $u_t,s_t,F_t,G_t,R_t,y_t$ | Single-channel SSM example in B.9. In the scalar case, $a_t$ is the factor for the previous state and $b_t$ the factor for the new signal. Input and output are scalars. The state $s_t$ is a column with $m$ entries. The shapes of $F_t,G_t,R_t$ are $m\times m$, $m\times1$, and $1\times m$, respectively. The symbol $F_t$ is distinct from the CNN residual branch $F(X)$. |
