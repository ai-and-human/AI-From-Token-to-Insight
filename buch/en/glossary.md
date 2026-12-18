# Glossary of technical terms

English edition · Version 2.0

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [X](#x)

## A

- **A2A (Agent2Agent Protocol)** – Standardized communication between independent AI agents.
- **Action potential** – Electrical impulse in an excitable cell that can propagate along the axon.
- **Activation function** – Usually a nonlinear function that transforms intermediate values of a neural network.
- **Adam and AdamW** – Adaptive optimization methods for updating model weights.
- **Agent evaluation** – Assessment of result quality, process and safety.
- **Agent iteration** – One pass through a repeated agent cycle.
- **Agent memory** – Management of current, task-specific and longer-term stored information.
- **Agent run** – A complete task execution by an agent.
- **Agentic AI** – AI system with goal-directed control of tasks and tools.
- **Anisotropy** – The distribution of vectors depends on direction.
- **Anthropomorphism** – Attribution of human qualities, feelings or intentions to nonhuman systems or beings.
- **Arithmetic intensity** – Ratio of computational operations performed to bytes of data transferred.
- **Artificial neuron** – Mathematical unit that processes weighted inputs and a bias using an activation function.
- **Attention** – A mechanism that combines information from different token positions using weights.
- **Attention logits** – Query-key dot products, usually scaled, computed before softmax.
- **Attention matrix** – Matrix of weights with which accessible token positions contribute to the attention outputs.
- **Attention score** – A value describing the match between a query and a key before softmax weighting.
- **Audio codec** – Method for encoding and decoding audio signals. A neural codec can represent sound as a sequence of codebook indices.
- **Audio encoder** – Neural encoder that generates feature vectors from audio signals.
- **Audio fingerprint** – Identifier derived from characteristic time-frequency patterns for matching a recording.
- **Audio tokens** – Discrete codes for audio features that a generator can produce instead of individual sound samples.
  - Example in C.8
- **Autoencoder** – A neural network that learns to reconstruct its input from an internal representation.
  - Example in C.4
- **Automatic speech recognition (ASR)** – Conversion of spoken language into text.
  - Example in C.7
- **Automation bias** – Excessive reliance on technical recommendations despite potential warning signs.
- **Autonomic nervous system** – Regulates heart rate, digestion and glandular activity, among other functions.
- **Autoregressive generation** – Generation of new tokens conditioned on the existing sequence.
- **AWQ (Activation-aware Weight Quantization)** – Quantization that takes particularly influential weights into account during compression.

## B

- **Backpropagation** – Computes how the training loss depends on the model parameters. (Chapter 1)
  - Chapter 5: Method for calculating gradients of an error backward through the neural network.
  - Worked example in A.6
- **Backward pass** – Backward calculation of gradients for the trainable parameters.
- **Batch** – Group of training examples processed together for an optimization step.
  - Example in D.6
- **Bayes' theorem** – Relates conditional probabilities and allows the direction of conditioning to be reversed.
  - Worked example in A.7
- **Benchmark** – Standardized tasks with a defined evaluation procedure for comparing performance.
- **BERT** – Transformer encoder that can use context on both sides of a token.
- **BF16 (Bfloat16)** – 16-bit floating-point format with eight exponent bits and seven explicit fraction bits.
- **Bias** – A systematic deviation from a reference standard. Social judgements require a justification for the chosen standard.
- **Bit depth** – Number of bits for a quantized audio sample or color channel.
- **BM25** – Ranks passages using term frequency, term rarity and passage length.
- **Boltzmann machine** – Probabilistic neural network with energy-dependent state probabilities.
- **Byte pair encoding (BPE)** – A procedure for progressively forming frequent token building blocks from smaller units.

## C

- **Computational graph** – Shows how the outputs of individual operations become inputs to subsequent operations.
- **Context vector** – The representation of a token at a specific position after the model has processed its context.
- **Convergence** – Approach of iterates to a limiting value, here a loss minimum.

- **Canny edge detection** – Classical algorithm for detecting distinct changes in brightness without model training.
- **Catastrophic forgetting** – Impairment of previously learned abilities during further training of a network.
- **Causal masking** – Prevents autoregressive attention from accessing future token positions.
  - Example in B.7
- **Causality** – Cause-and-effect relationship that does not follow from statistical association alone.
- **CLI (Command-Line Interface)** – A text interface through which a person or program runs commands with arguments.
- **Chain rule of differential calculus** – Computes derivatives of composite functions; the mathematical basis of backpropagation.
  - Worked example in A.5
- **Chain rule of probability** – Factorizes the joint probability of a sequence into a product of conditional probabilities.
  - Worked example in A.7
- **Chunk** – Searchable passage into which longer documents are divided for RAG.
- **Chunking** – Division of a document into suitable passages for subsequent retrieval.
- **CLIP (Contrastive Language–Image Pre-training)** – Image and text encoders whose representations become comparable through contrastive learning.
  - Example in C.3
- **CLIP / zero-shot classification** – Comparison of learned image and text representations to classify without additional labeled examples for the particular task.
- **Cloud AI** – An AI application whose model runs on an external provider's servers.
- **Cloud chat** – A chat application in which the language model runs on an external provider's servers.
- **CNN (convolutional neural network)** – Neural network that processes local features through convolutions.
  - Example in B.3
- **Compaction** – Compression of a longer history into a shorter summary.
- **Complementary learning systems** – A model of how rapid learning of individual episodes complements gradual learning of regularities.
- **Conformer (Convolution-augmented Transformer)** – Architecture combining convolutions with attention, for example for speech recognition.
- **Consciousness** – Encompasses distinguishable aspects including arousal, access to information, self-awareness and subjective experience.
- **Context engineering** – Selection, assembly and provision of the information a model needs for its task.
  - Chapter 10: Selection and provision of information needed for a model call.
- **Context window** – Limit on the number of tokens a model can consider as context during processing.
  - Example in D.3
- **Contextual representation** – A vector representation influenced by the processing of surrounding tokens.
- **Continuous batching** – Dynamic joint processing of ongoing requests, allowing new requests to join and completed ones to leave.
  - Example in D.6
- **Contrastive learning** – Training method that matches corresponding multimodal pairs more strongly than mismatched pairs.
  - Example in C.3
- **Cosine similarity** – Compares the directions of vectors and thus their geometric similarity.
  - Worked example in A.3
- **CPU (Central Processing Unit)** – The main processor that executes programs and coordinates their operation. (Chapter 1)
  - Chapter 8: Main processor with versatile computing cores for executing programs.
- **CPU offloading** – Placing parts of the model or computations in CPU-side system memory.
- **Creativity and consciousness** – Creative results, creative processes and subjective experience must be examined separately.
- **Cross-attention** – Attention in which query and key/value can originate from different sources.
  - Example in B.6
  - Example in C.6
- **Cross-entropy loss** – Error measure comparing predicted probabilities with the actual target tokens.
  - Worked example in A.8

## D

- **Decode** – Inference phase in which the model generates new tokens after prefill.
- **Decoding** – Repeatedly generating new tokens while taking the existing sequence into account.
- **Demographic parity** – The groups have the same overall selection rate.
- **Diffusion models** – Generation method that progressively calculates structured representations from noise.
  - Example in C.5
- **Diffusion Transformer (DiT)** – Transformer architecture for predictions within a diffusion process.
  - Example in C.6
- **Dopamine** – Neurotransmitter with diverse functions, including learning and reward signaling.
- **Dot product** – Multiplies and sums corresponding vector components; the basis of many similarity calculations.
  - Worked example in A.3
- **DPO (Direct Preference Optimization)** – Method for directly adapting a model using preference data without a separate reward model.
- **Draft model** – Usually a smaller model that proposes tokens for the target model to verify during speculative decoding.

## E

- **Economics of intelligence** – Assessment of the suitability, costs and benefits of AI for particular tasks.
- **Effective dimension** – A measure of how evenly the variance is distributed across principal directions.
- **Eigenvalue** – Factor by which a linear transformation multiplies a corresponding eigenvector.
- **Eigenvector** – Nonzero vector that a linear transformation multiplies by a scalar called its eigenvalue.
- **Embedding matrix** – A trainable table of numerical vectors associated with individual tokens. (Chapter 1)
  - Chapter 2: A trainable table mapping token IDs to their associated vectors.
- **Embedding model** – Model that converts texts into comparable vector representations.
- **Embedding vector** – A learned numerical representation of a token; related usage can lead to similar vectors.
- **Emergence** – Properties of an overall system arising from interactions of its components.
- **End-to-end latency** – Elapsed time from a specified input event to a specified output event.
- **Energy efficiency** – Ratio of a defined result or task performance to the energy used.
- **Epoch** – One pass through the designated training dataset.
- **Equal opportunity** – Among those who passed, the same proportion in each group receives an invitation.
- **Equalized odds** – Both the true positive rate and the false positive rate match across groups.
- **Euler method** – Approximates the next state by adding the current rate of change times the step size to the present state.

## F

- **Fairness criterion** – A standard for evaluating decisions, such as requiring equal selection rates among qualified people across groups.
- **FAISS** – Library for efficient vector similarity search and indexing.
- **False positive rate** – The proportion of actual negative cases incorrectly classified as positive.
- **Fan-out / fan-in** – Parallel distribution of tasks and subsequent combination of their results.
- **Feedforward network** – Network without feedback that further processes each token position in the transformer using the same layer parameters.
- **Fine-tuning** – Further training of a pretrained model for specific tasks or data.
- **Flow matching** – Training approach that learns a time-dependent vector field for continuous generative processes.
  - Example in C.6
- **Forms of memory** – Sensory, working, episodic, semantic and procedural memory.
- **Forward pass** – Calculation of the model prediction from the input and current parameters.
- **Fourier transform** – Analysis method describing a signal in terms of its frequency components.
- **Fovea centralis** – Small retinal region with particularly high spatial resolution under good lighting conditions.
- **FP16 / FP32** – Floating-point formats with 16 and 32 bits per numerical value, respectively.

## G

- **GAN (Generative Adversarial Network)** – Generative model in which the generator and discriminator are trained against one another.
  - Example in C.5
- **GELU (Gaussian Error Linear Unit)** – Nonlinear activation function used, among other places, in the GPT-2 MLP.
- **Generalization** – Successful application of learned relationships to new examples.
- **GGML** – Tensor library for machine learning used by llama.cpp and other software.
- **GGUF (GGML Universal File)** – Binary file format for storing model weights and metadata, not a quantization algorithm itself.
- **GNWT / IIT** – Two scientific theories of consciousness: global neuronal workspace theory and integrated information theory.
- **Goodhart's law** – An optimized metric can lose its significance as a measure of quality.
- **GPT** – Family of autoregressive transformer models that use causal attention to predict the next token.
- **GPTQ** – Method for quantizing already trained model weights.
- **GPU (Graphics Processing Unit)** – A parallel processor that can efficiently perform many matrix computations. (Chapter 1)
  - Chapter 8: Parallel processor that is particularly efficient at performing matrix operations.
- **GPU offloading** – Running some or all model layers on the GPU.
  - Example in D.5
- **Gradient** – Describes how an error changes when model parameters change.
  - Worked example in A.5
- **Gradient accumulation** – Accumulation of gradients from several micro-batches before a parameter update.
- **Gradient clipping** – Limiting large gradients to stabilize training.
- **Gradient descent** – Optimization method that gradually adjusts parameters using gradients.
  - Worked example in A.9
- **Greedy decoding** – Selection of the most probable next token at each step.
- **GRU (gated recurrent unit)** – Recurrent cell that controls its state through a reset gate and an update gate.
- **Guardrails** – Independent checks of inputs, outputs and tool calls.

## H

- **Habituation** – A learned decrease in response to a repeated stimulus.
- **Hallucination** – Convincingly worded but factually incorrect or insufficiently supported model statement.
- **HBM (High Bandwidth Memory)** – High-bandwidth memory technology using stacked chips and wide interfaces.
- **Heartbeat** – Scheduled activation of an agent for periodic checking.
- **Hebbian learning** – Simplified learning principle in which joint neural activity changes connection strengths.
- **Helmholtz free energy** – Thermodynamic potential F = U − TS; related to the partition function in statistical models.
- **Hidden state** – Internal, context-dependent vector representation within the transformer.
- **Homeostasis / allostasis** – Maintenance of functional internal states and anticipatory adaptation of regulation, respectively.
- **Homeostatic plasticity** – Regulatory mechanisms that maintain neural activity within functional ranges.
- **Hooks** – Programmable intervention points in an agent's execution.
- **Hopfield network / attractor** – Associative network with stable states toward which its dynamics may evolve.
- **Human-in-the-loop (HITL)** – Human control or approval at predefined points.
- **Human–AI complementarity** – Complementary information and capabilities of humans and AI.
- **Human–AI synergy** – Combined performance that, in the case of strong synergy, exceeds that of either individual partner.
- **Hybrid search** – Combines, for example, keyword search and semantic vector search.
- **Hypersphere** – The set of all points at a fixed distance from the center.

## I

- **Image patch** – Small image region that can be arranged into a vector for processing.
- **Inference** – Applying an already trained model to compute a prediction or output. (Chapter 1)
  - Chapter 6: Use of a trained model to calculate a prediction or output.
- **Inference engine** – Runtime software that computes predictions using the model structure and weights. (Chapter 1)
  - Chapter 6: Runtime software that loads model weights and executes computations.
  - Chapter 8: Software that loads model weights and performs model computations at runtime.
- **Inference server** – A software service that accepts model requests and carries out the computation.
- **Instruction-tuning** – Additional training adapting a model to processing instructions.
- **INT4 / INT8** – Integer formats with four and eight bits per quantized value, respectively, supplemented by quantization metadata.
- **Intersectionality** – Examines how multiple characteristics interact. Group averages can conceal disadvantages at their intersections.
- **Intuition** – An experience-based insight whose correctness must be tested.

## J

- **Joint embedding space** – Vector space in which representations of different modalities can be compared.

## K

- **Keep Alive** – Specifies how long an inference engine should keep an idle model loaded after a request.
- **Key (K)** – Comparison representation of a token position against which a query is evaluated in attention.
- **Keyword search** – Search for matching words or character sequences in documents.
- **KL divergence** – Expected additional information cost of using a distribution $q$ in place of the true distribution $p$.
- **KV cache (Key-Value Cache)** – Cache of previously calculated key and value states that accelerates text generation.
  - Example in B.9
  - Example in D.5
- **KV cache quantization** – Stores keys and values at reduced precision to lower the memory required for the cache.

## L

- **Language model** – A model that represents linguistic relationships and evaluates possible continuations.
- **Latency** – Time delay, for example until the first output or between response steps.
- **Latent diffusion** – Diffusion method operating predominantly in a compact internal image representation.
  - Example in C.6
- **Layer normalization** – Normalization of activations within neural network layers.
- **Lean / formal proof** – Lean is a proof assistant that checks whether the steps of a formal proof follow from the stated assumptions.
- **Learning rate** – Controls the size of parameter changes during optimization.
  - Worked example in A.9
- **Least privilege** – Granting only the permissions necessary for a task.
- **Legal responsibility** – Technical autonomy of an AI system does not imply independent legal personality.
- **Likelihood** – Considers the probability of observed data as a function of model parameters.
- **Linear projection** – Trainable matrix mapping that converts, for example, pixel values into patch embeddings.
- **Living document** – Digital, version-controlled document that can be continuously updated.
- **llama.cpp** – Inference software for language models, particularly in GGUF format, on CPUs and various GPU backends.
- **LM Studio** – Graphical application and local API server for loading and running models.
- **Local AI** – AI in which the model runs on infrastructure owned or controlled by the user.
- **Logarithm** – The logarithm of a positive number to base $b$ is the exponent to which $b$ must be raised to obtain that number, with $b>0$ and $b\ne 1$.
- **Logits** – Raw scores before conversion to a probability distribution.
- **LoRA (Low-Rank Adaptation)** – Parameter-efficient adaptation in which additional low-rank matrices are trained.
- **Loss** – An error measure that compares the model's prediction with the training target.
- **Loss function** – Measures the deviation of a model prediction from the training target.
- **LSTM (long short-term memory)** – Recurrent cell with gates that control what to retain, add to and read from a cell state.

## M

- **Mamba** – Selective state space model that updates a fixed-size state in each layer during decoding.
  - Example in B.9
- **Marginal benefit** – Additional benefit of a more capable solution relative to its additional cost.
- **Matrix** – Rectangular array of numbers in rows and columns.
- **MCP (Model Context Protocol)** – Open protocol for integrating tools and information services.
- **Mel spectrogram** – Time-frequency representation of an audio signal with perceptually motivated frequency bands.
  - Example in C.7
- **Memory bandwidth** – The amount of data that can be transferred between memory and computing units per unit of time. (Chapter 1)
  - Chapter 6: Amount of data that can be transferred between memory and computing units per second.
- **Memory consolidation** – Stabilization and reorganization of memories.
- **Memory engram** – Neural memory trace involved in a remembered experience.
- **Metadata** – Supplementary information about a chunk, such as source, position and associated document.
- **Metadata filter** – Restricts retrieval using stored attributes such as permitted reader roles.
- **METR (Model Evaluation and Threat Research)** – Research organization evaluating advanced AI and its risks.
- **Min-p** – Retains tokens whose probability reaches at least the specified fraction of the highest token probability.
- **Misinformation effect** – Alteration of memory by subsequent misleading information.
- **MLP (Multi-Layer Perceptron)** – Multilayer feedforward network that transforms token features within the transformer.
  - Example in B.2
- **MLX** – Machine-learning framework for Apple Silicon that uses its memory architecture.
- **MMDiT (Multimodal Diffusion Transformer)** – Transformer architecture connecting text and image features in the generative process.
- **Modality** – Type of information, such as image, sound or text. JPEG and PNG are two formats for the same visual modality.
- **Model parameters** – Numerical values learned during training, especially weights and, where applicable, bias values.
- **MoE (Mixture of Experts)** – Architecture that selectively uses expert subnetworks.
  - Example in B.8
- **Momentum** – Method incorporating earlier gradients when calculating the update direction.
- **Monte Carlo simulation** – Estimates a quantity by repeating random trials.
- **Multi-agent system (MAS)** – Collaboration of several AI agents on a task.
- **Multi-head attention** – Several parallel attention computations with different learned projections.
- **Multi-Token Prediction (MTP)** – A method that considers multiple future token positions in prediction.
  - Example in D.1
- **Multimodal AI** – AI that can process or generate more than one type of information.
  - Example in C.1
- **Multimodal fusion** – Combines information from different modalities for shared tasks.
  - Example in C.9
- **Multimodal hallucination** – Incorrect recognition, interpretation or association of image, audio, video and text content.

## N

- **N-gram** – Sequence of N consecutive elements, such as tokens; N-gram embeddings represent such local sequences using learned vectors.
- **Neighborhood** – The tokens in a candidate set that are closest by cosine similarity.
- **Neural network** – A set of interconnected mathematical units with trainable parameters, loosely inspired by biological neural networks.
- **NeuroAI** – Research field at the intersection of neuroscience, cognitive science and AI.
- **Neuromorphic computing** – Computing architectures inspired by principles of biological information processing.
- **Next-token prediction** – Training objective in which the next token of a sequence is predicted.
- **Node of Ranvier** – Short gap in the myelin sheath where the action potential is regenerated.
- **Normalization** – Scaling vectors, for example to a particular length or numerical distribution.
- **Novelty search** – Search method favoring novel behavior rather than exclusively maximizing a predefined objective.
- **Nyquist–Shannon sampling theorem** – Condition for unambiguous reconstruction of a band-limited signal from samples: the sampling rate must exceed twice the highest frequency present.

## O

- **Occupational stereotype** – A generalized association between an occupation and a group. The experiment uses pronoun choice as an indicator of such associations.
- **Output limit** – Upper bound on newly generated tokens. Some interfaces include reasoning tokens in this count.
- **Overfitting** – Fitting patterns particular to the training set or noise at the expense of generalization.

- **Ollama** – Software for deploying models locally and running inference.
- **One-hot encoding** – Representation of a discrete choice as a vector containing one 1 and otherwise zeros.
- **Open Source AI** – An AI system whose openness goes beyond the availability of weights and is subject to specific criteria.
- **Open weights** – Available model parameters whose license does not necessarily imply open training data.
- **Optical flow** – Estimates apparent motion displacements between video frames.
- **Optimizer** – Algorithm updating model parameters using gradients and, where applicable, additional state variables.
- **Orchestration** – Coordination of agents, work steps and tools.
- **Overlap** – Shared text region of adjacent chunks, which can reduce information loss at boundaries.

## P

- **PagedAttention** – Block-based memory management for KV caches to use memory efficiently across many requests.
- **Parameter** – A learned numerical value, such as a weight or bias in a neural network.
- **Parametric knowledge** – Information represented in a distributed manner across trained model parameters.
- **Patches** – Small image regions that serve as input elements for a vision transformer.
  - Example in C.2
- **Pattern completion** – A partial cue reactivates a more complete memory pattern.
- **Pattern separation** – Similar experiences are encoded in distinct activity patterns.
- **Perceptron** – A unit that compares a weighted sum of inputs with a threshold and returns a binary value.
  - Example in B.1
- **Perplexity (PPL)** – Metric of a language model's predictive performance on text data.
  - Worked example in A.8
  - Perplexity and top-1 predictions in E.4
- **Pixel (picture element)** – Individual picture element of a raster image.
- **Positional embedding** – A vector that contributes information about a token's position to the input representation.
- **Positional encoding** – Supplements token representations with information about their position in a sequence.
- **Precision@k** – Fraction of the first k results that are relevant.
- **Prefill** – Processing existing input tokens before generating the output step by step. (Chapter 1)
  - Chapter 6: Phase in which the model processes the existing prompt tokens.
  - Example in D.6
- **Pretraining** – The foundational training phase in which a model learns linguistic relationships from large amounts of data. (Chapter 1)
  - Chapter 5: Foundational training of a model on extensive data.
- **Principal component analysis (PCA)** – Finds mutually perpendicular directions in order of decreasing explained variance.
  - Worked example in A.4
- **Probability distribution** – Describes how the model evaluates possible next tokens.
- **Prompt** – An input or instruction on the basis of which a model answers.
- **Prompt engineering** – Design of the task description and instructions supplied to the language model.
  - Chapter 10: Design of instructions for a language model.
- **Prompt injection** – Attempt to manipulate a model using embedded instructions in external content.
- **Proprioception** – Perception of the position and movement of one's own body.

## Q

- **Q4_K_M** – Mixed quantization variant from the llama.cpp ecosystem.
- **Qdrant** – Vector database that stores and searches embeddings and can filter results by metadata.
- **Quantization** – Storage and computational techniques using reduced numerical precision.
- **Query (Q)** – Search representation of a token position, compared with keys at accessible positions.

## R

- **RAG (Retrieval-Augmented Generation)** – Supplements model responses with information selectively retrieved from external sources.
  - Chapter 10: Targeted retrieval of external information for a model response.
- **ReAct (Reasoning and Acting)** – Repeated alternation of decision-making, action and observation.
- **Reasoning** – Step-by-step processing of information to solve a task.
  - Chapter 10: Multistep inference, for example on logical or mathematical tasks.
  - Example in D.2
- **Rebound effect** – Increased use can partly or entirely offset savings from improved efficiency.
- **Recall@k** – Proportion of the required relevant passages found among the first k search results.
- **Recursive self-improvement** – AI-assisted improvement of methods for developing more capable AI systems.
- **Reference** – Predetermined expected answer and required source passages for evaluating a RAG system.
- **Representation bias** – Arises when data inadequately represent certain groups or situations for the intended use.
- **Reproducibility** – Repeatability of a finding or search process under defined conditions.
- **Residual connection** – Connection that adds a layer's input to the transformed signal.
  - Example in B.4
- **Residual vector quantization (RVQ)** – Successive codebooks approximate a vector. Each additional codebook encodes the remaining error.
- **ResNet (residual network)** – Network whose blocks add a learned change to the input or its projection via a shortcut.
- **Retrieval** – Search for relevant document passages in response to a query.
- **Reward hacking** – Optimization of an evaluation metric while circumventing the intended task.
- **Reward prediction error** – Difference between received and expected reward in a simplified learning model.
- **RGB (red, green, blue)** – Color model in which each pixel can be represented by three color channels.
- **Riemann hypothesis** – Conjecture that all nontrivial zeros of the Riemann zeta function have real part 1/2.
- **RLHF (Reinforcement Learning from Human Feedback)** – Adaptation of a language model using reinforcement learning based on human preference evaluations.
- **RMSNorm (Root Mean Square Layer Normalization)** – Normalization by the root mean square followed by weighting of individual coordinates.
- **RNN (recurrent neural network)** – Processes a sequence one step at a time, carrying a state forward from the previous step.
- **Roofline model** – Explains performance limits in terms of computing performance, memory bandwidth and arithmetic intensity.
- **RoPE (Rotary Position Embedding)** – Encodes positions by rotating pairs of query and key components before the dot products; incorporates relative position differences.
- **Router** – Learned component of a MoE model that selects appropriate experts for each token position.
  - Example in B.8

## S

- **Saltatory conduction** – Propagation in which action potentials are regenerated at successive nodes of Ranvier.
- **Sampling** – Selection of the next token from candidates evaluated by the model.
- **Sampling rate** – Number of audio samples per second and channel.
- **Sampling temperature** – Parameter controlling the concentration of the probability distribution before token selection.
  - Chapter 12: Parameter that changes token selection probabilities, not model weights.
  - Example in D.4
- **Sandboxing** – Execution of programs in a technically restricted environment.
- **Scalar** – A single numerical value, such as an entry in a matrix.
- **Scale and zero-point** – Scaling factor and, where applicable, integer offset used to represent quantized values.
- **Schanuel’s conjecture** – A statement about numbers and their exponentials that implies the algebraic independence of $e$ and $\pi$.
- **Scientific hypothesis** – A precisely formulated, testable conjecture about a relationship.
- **Selective attention** – Focusing on some of the available information, such as a single voice in a crowd.
- **Self-attention** – Connects token positions in an input sequence through query, key and value vectors.
  - Example in B.7
- **Self-supervised learning** – Training whose targets are obtained from the available data itself.
- **Semantic search** – Search for texts that are similar in meaning, for example using embedding vectors.
- **Seq2Seq (sequence-to-sequence)** – Maps an input sequence to a possibly different-length output sequence, for example in translation.
- **SGD (Stochastic Gradient Descent)** – Gradient descent with individual training examples or, in common broader usage, small batches.
- **Shannon entropy** – Expected information content of a random outcome under its probability distribution.
- **Skip connection** – Connects nonadjacent layers or resolution levels to preserve information.
- **Softmax** – Converts a list of scores into nonnegative weights that sum to one.
- **Spectrogram** – Shows how the frequency components of an audio signal change over time.
  - Example in C.7
- **State space model (SSM)** – Describes how inputs change an internal state and how that state gives rise to outputs.
- **STDP (spike-timing-dependent plasticity)** – Synaptic plasticity that depends on the relative timing of neural spikes.
- **STFT (Short-Time Fourier Transform)** – Frequency analysis of short, usually overlapping time windows of an audio signal.
- **Speculative decoding** – The main model checks several proposed tokens in one pass.
  - Example in D.1
- **Stopping condition** – Rule that ends or interrupts an agent run.
- **SVG (Scalable Vector Graphics)** – XML-based format for scalable, geometrically editable vector graphics.
- **Sycophancy** – A model's tendency to affirm opinions instead of examining them critically.
- **Symbol grounding problem** – Question of how symbols acquire meaning independently of external interpretation.
- **Synapse** – Junction transmitting signals between neurons or to other target cells.
- **Synaptic plasticity** – Change in the efficacy of synaptic connections.

## T

- **Target sequence** – Sequence of known target tokens shifted by one token during next-token training.
- **Temporal attention** – Connects features at different points in time in a video sequence.
- **Temporal-difference learning** – Learning from the difference between a value estimate and an updated estimate based on reward and the next state.
- **Tensor** – In PyTorch, an array of values with one or more axes, or a single scalar.
- **Text-to-speech (TTS)** – Generation of audible speech from text.
  - Example in C.8
- **Thinking** – A supported inference mode in which a model produces additional reasoning tokens before or alongside its final answer.
  - Example in D.2
- **Thinking budget** – Upper bound on the number of reasoning tokens where the model and engine support this setting.
- **Throughput** – Total number of tokens processed or generated by the system per unit of time.
  - Example in D.6
- **Token** – An element of tokenized text, such as part of a word or a punctuation mark.
- **Token ID** – An integer identifier assigned to a token by the tokenizer.
- **Tokenization** – Splitting input text into tokens according to a fixed vocabulary.
- **Tokenizer** – A procedure or software that converts text into tokens and corresponding token IDs.
- **Tool** – Program function or external service an agent can use.
- **Tool calling (function calling)** – Structured tool request generated by a language model.
- **Top-k (retrieval)** – Selection of the k highest-scoring passages for a search query.
- **Top-k sampling** – Restricts the candidates for next-token selection to the k highest-scoring tokens.
  - Example in D.4
- **Top-p sampling (Nucleus sampling)** – Uses the smallest set of most probable tokens whose cumulative probability reaches a threshold.
  - Example in D.4
- **TPOT (Time per Output Token)** – Average time per further generated token during decode.
- **Transfer of learning** – Applying a learned principle to a new task or situation.
- **Transformer** – Neural architecture with attention, MLPs and other layers for processing sequences.
  - Example in B.7
- **TTFT (Time to First Token)** – Time from receipt of a request until the first generated token becomes available.
  - Chapter 8: Time from the request to the first generated token.
  - Example in D.7

## U

- **Underfitting** – Failure to capture relevant patterns; often both training and validation error remain high.

- **U-Net** – Network architecture with multiple resolution levels and skip connections, for example for diffusion.
  - Example in C.4
- **Unified memory** – Memory architecture in which the CPU and GPU access jointly managed memory.

## V

- **VAE (variational autoencoder)** – Autoencoder whose encoder produces the parameters of a distribution over latent codes.
- **Value (V)** – A feature vector contributing to the result according to its attention weight.
- **Variance** – Expected squared deviation of a random variable from its mean.
- **Variation and selection** – Generation of different variants and selection according to conditions or evaluation criteria.
- **Variational free energy** – Information-theoretic quantity in probabilistic inference, not measured brain energy.
- **Vector** – Represented in coordinates by an ordered sequence of numbers.
- **Vector database** – System for storing and searching high-dimensional embeddings by similarity.
- **Vector index** – Data structure that accelerates similarity search in a collection of vectors.
- **Vector norm** – Euclidean length of a vector, calculated as the square root of the sum of its squared components.
  - Worked example in A.3
- **Vector space** – A mathematical space in which token or image representations take the form of vectors.
  - Worked example in A.3
- **Video compression** – Reduces the storage requirements of video, for example through motion prediction and residuals.
- **Video frame** – Individual image in a temporally ordered video sequence.
- **Vision Transformer (ViT)** – Transformer that processes image patches as an input sequence.
  - Example in C.2
- **Vision-language model (VLM)** – Model that connects visual and linguistic information, for example to answer questions about a photograph.
- **vLLM** – Runtime software designed for efficient LLM inference and processing many simultaneous requests.
- **Vocabulary** – The set of tokens that the tokenizer can distinguish.
- **VRAM (Video Random Access Memory)** – Memory of a dedicated graphics card for weights, caches and other runtime data.
  - Chapter 8: Dedicated GPU memory for weights, KV caches and other runtime data.

## W

- **Warmup** – Gradual increase of the learning rate at the start of training.
- **Wason selection task** – A logic problem in which you choose which cards to turn over to find any violation of an if–then rule.
- **Weight matrices WQ, WK and WV** – Trainable matrices whose projections of the input produce query, key and value vectors.
- **Word boundary** – In the word experiment, an allowed character or end marker following the final token of a word.
- **Working memory** – Short-term availability and manipulation of information.
- **World model** – Internal representation of relationships and possible states of an environment.

## X

- **XOR (exclusive OR)** – The output is 1 exactly when one of the two binary inputs is 1 and the other is 0.

