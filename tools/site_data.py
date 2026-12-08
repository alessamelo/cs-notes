"""Site manifest: areas, courses, units and pages.

Every page listed here gets the shared template (header, breadcrumb, table of
contents, previous/next links) when ``python tools/build.py`` runs, and appears
on its course landing page in this order.

Page tuple: (file, title, short description, kind)
kind is one of: theory, practice, exercise, reference
"""

AREAS = [
    ("ai", "Artificial Intelligence and Intelligent Systems"),
    ("ml", "Machine Learning and Language Technologies"),
    ("math", "Mathematical and Optimization Methods"),
    ("systems", "Computer Systems and Networks"),
    ("software", "Programming, Software and Web Development"),
    ("research", "Research and Scientific Communication"),
]

COURSES = [
    # ------------------------------------------------------------------ AI
    {
        "dir": "AI",
        "title": "Artificial Intelligence",
        "area": "ai",
        "status": "completed",
        "description": "Machine-learning foundations for AI: supervised and unsupervised learning, linear regression, perceptrons, activation functions and multilayer perceptrons.",
        "about": """
<p>This course introduces the learning-from-data view of artificial intelligence. It starts with the
difference between supervised and unsupervised learning, builds up linear regression as the simplest
trainable model, and then moves from the single perceptron to multilayer networks.</p>
<p>Units 3 to 5 of the original syllabus (training, deep architectures and frameworks) overlap almost
completely with the <a href="../Neural_Networks/index.html">Neural Networks</a> course, so they are linked
there instead of being duplicated.</p>""",
        "units": [
            {"title": "Introduction to Machine Learning", "pages": [
                ("Notes/Supervised_no_supervised.html", "Supervised and Unsupervised Learning", "Learning paradigms illustrated with the Iris dataset.", "theory"),
                ("Notes/Supervised.html", "Training, Testing and Model Parameters", "Train/test splits, parameters vs. hyperparameters, k-NN and k-means.", "theory"),
                ("Notes/Linear_Regression.html", "Linear Regression and Data Preprocessing", "Simple and multiple regression, MSE, label and one-hot encoding.", "practice"),
            ]},
            {"title": "Artificial Neural Networks", "pages": [
                ("Notes/Perceptron.html", "Perceptrons and Neural Networks", "From the McCulloch–Pitts neuron to fully connected networks and the XOR problem.", "theory"),
                ("Notes/Activation_Functions.html", "Activation Functions", "Sigmoid, softmax, bias and the matrix notation of an MLP.", "theory"),
                ("Notes/MLP.html", "Multilayer Perceptron (MLP)", "Architecture, forward and backward propagation, grid search and overfitting.", "practice"),
            ]},
            {"title": "Training, Deep Architectures and Tools", "links": [
                ("../Neural_Networks/Notes/Training_Neural_Networks.html", "Training neural networks: loss, optimizers, regularization, evaluation"),
                ("../Neural_Networks/Notes/CNNs.html", "Convolutional neural networks"),
                ("../Neural_Networks/Notes/RNNs.html", "Recurrent neural networks"),
                ("../Natural_Language_Processing/Notes/Transformers.html", "Attention and Transformers"),
                ("../Neural_Networks/Notes/Frameworks_and_Practice.html", "Scikit-learn, PyTorch, Keras and deployment"),
            ]},
        ],
        "references": [
            ("Géron, A. Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (3rd ed.). O'Reilly, 2022.", None),
            ("Russell, S. & Norvig, P. Artificial Intelligence: A Modern Approach (4th ed.). Pearson, 2020.", None),
            ("scikit-learn User Guide", "https://scikit-learn.org/stable/user_guide.html"),
        ],
    },
    # -------------------------------------------------------- Intelligent Agents
    {
        "dir": "Intelligent_Agents",
        "title": "Intelligent Agents",
        "area": "ai",
        "status": "completed",
        "description": "Reinforcement learning from MDPs and Bellman equations to dynamic programming, Monte Carlo, temporal-difference learning and DQN, followed by LLM-based agents, prompting and RAG.",
        "about": """
<p>The course follows the path from classical reinforcement learning to agents built on large language
models. Units 1 and 2 develop the theory (Markov decision processes, value functions, Bellman equations)
and the tabular solution methods. Unit 3 scales value-based methods with neural networks, and Unit 4
studies how LLMs are prompted, made to reason, and connected to external knowledge.</p>""",
        "units": [
            {"title": "Reinforcement Learning and Markov Decision Processes", "pages": [
                ("Unit_01/introduction.html", "Historical Background of Intelligent Agents", "From cybernetics and early AI to modern learning agents.", "theory"),
                ("Unit_01/Class2.html", "Reinforcement Learning Principles", "Agent, environment, reward and the exploration–exploitation trade-off.", "theory"),
                ("Unit_01/Class2.2.html", "Types of Reinforcement Learning Tasks", "Episodic vs. continuing tasks and other task categories.", "theory"),
                ("Unit_01/Workshop1.html", "Workshop 1: Atari Breakout", "A first hands-on RL environment.", "practice"),
                ("Unit_01/Class3.html", "MDPs and Markov Processes", "Markov property, Markov chains and decision processes.", "theory"),
                ("Unit_01/Class4.html", "Policy, Reward and Value Functions", "Returns, discounting, state and action values.", "theory"),
                ("Unit_01/Class5.html", "Bellman Equations and Optimality", "Bellman expectation and optimality equations.", "theory"),
                ("Unit_01/Class8.html", "Markov Decision Processes — Part 3", "Worked Bellman examples and review.", "exercise"),
            ]},
            {"title": "Tabular Solution Methods", "pages": [
                ("Unit_02/Dynamic_Programming.html", "Dynamic Programming", "Policy evaluation, policy improvement and value iteration.", "theory"),
                ("Unit_02/Monte_Carlo_methods.html", "Monte Carlo Methods", "Model-free evaluation from complete episodes.", "theory"),
                ("Unit_02/Incremental_methods.html", "Incremental Monte Carlo Updates", "Running averages and the step towards TD learning.", "theory"),
                ("Unit_02/Summary.html", "Summary: MDPs, Bellman, DP and Monte Carlo", "Consolidated review of Units 1–2.", "reference"),
                ("Unit_02/Temporal_Difference.html", "Temporal Difference: SARSA and Q-Learning", "On-policy and off-policy TD control.", "theory"),
            ]},
            {"title": "Deep Reinforcement Learning and Generative AI", "pages": [
                ("Unit_03/DQN.html", "Deep Q-Networks (DQN)", "Function approximation for Q-learning.", "theory"),
                ("Unit_03/Double_DQN.html", "DQN and Double DQN", "Experience replay, target networks and overestimation bias.", "theory"),
                ("Unit_03/Generative_AI.html", "Generative AI and Prompt Engineering", "Generative models and first prompting principles.", "theory"),
            ]},
            {"title": "Large Language Models as Agents", "pages": [
                ("Unit_04/Promting_Design.html", "Prompt Design: Frozen Lake 4×4", "Designing prompts so an LLM can act in a grid world.", "practice"),
                ("Unit_04/Prompting_Engineering.html", "Prompt Engineering: Principles and Sampling", "Prompt structure, temperature, top-k and top-p.", "theory"),
                ("Unit_04/LLMs.html", "LLMs, Ollama, LangChain and Prompt Engineering", "Running local models and composing LLM pipelines.", "practice"),
                ("Unit_04/Implicit_and_Explicit_Reasoning.html", "Implicit and Explicit Reasoning in LLMs", "Chain-of-thought and other reasoning strategies.", "theory"),
                ("Unit_04/RAG.html", "RAG, LangGraph and n8n", "Retrieval-augmented generation and agent workflows.", "practice"),
            ]},
        ],
        "references": [
            ("Sutton, R. S. & Barto, A. G. Reinforcement Learning: An Introduction (2nd ed.). MIT Press, 2018.", "http://incompleteideas.net/book/the-book-2nd.html"),
            ("Mnih, V. et al. Human-level control through deep reinforcement learning. Nature 518, 529–533, 2015.", "https://doi.org/10.1038/nature14236"),
            ("van Hasselt, H., Guez, A. & Silver, D. Deep Reinforcement Learning with Double Q-learning. AAAI, 2016.", "https://arxiv.org/abs/1509.06461"),
            ("Gymnasium documentation", "https://gymnasium.farama.org/"),
            ("Lewis, P. et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS, 2020.", "https://arxiv.org/abs/2005.11401"),
        ],
    },
    # ------------------------------------------------------ Machine Learning
    {
        "dir": "Machine_Learning",
        "title": "Machine Learning",
        "area": "ml",
        "status": "completed",
        "description": "Data preprocessing, regularization and evaluation, clustering, decision trees and ensembles, federated learning, and hyperparameter optimization (Bayesian optimization, Hyperband, genetic algorithms).",
        "about": """
<p>The course works through the practical pipeline of a machine-learning project: preparing data,
controlling model complexity, choosing algorithms, and tuning hyperparameters. The last three notes
compare search strategies for hyperparameter optimization, from grid search to model-based and
evolutionary methods.</p>""",
        "units": [
            {"title": "Data and Model Fundamentals", "pages": [
                ("Notes/Data_processing.html", "Data Preprocessing and Handling", "Missing values, scaling, encoding and train/test leakage.", "practice"),
                ("Notes/Regularization.html", "Regularization and Model Evaluation", "Bias–variance, L1/L2, cross-validation and classification metrics.", "theory"),
                ("Notes/Federated_Learning.html", "Federated Learning", "Training across clients without centralizing data: FedAvg, non-IID data and privacy.", "theory"),
            ]},
            {"title": "Learning Algorithms", "pages": [
                ("Notes/Clustering.html", "Clustering Algorithms", "k-means, hierarchical clustering, DBSCAN and evaluation.", "theory"),
                ("Notes/Decision_Tree.html", "Decision Trees and Ensemble Learning", "Impurity measures, pruning, bagging, random forests and boosting.", "theory"),
            ]},
            {"title": "Hyperparameter Optimization", "pages": [
                ("Notes/Hyperparameter_Optimization.html", "Hyperparameter Optimization Methods", "Grid search, random search and the search-space view.", "theory"),
                ("Notes/Bayessian.html", "Bayesian Optimization", "Surrogate models and acquisition functions.", "theory"),
                ("Notes/Hyperband.html", "Hyperband", "Successive halving and resource allocation.", "theory"),
                ("Notes/Genetic_Algoritms.html", "Genetic Algorithms", "Selection, crossover and mutation for search.", "theory"),
            ]},
        ],
        "references": [
            ("Hastie, T., Tibshirani, R. & Friedman, J. The Elements of Statistical Learning (2nd ed.). Springer, 2009.", "https://hastie.su.domains/ElemStatLearn/"),
            ("James, G. et al. An Introduction to Statistical Learning (2nd ed.). Springer, 2021.", "https://www.statlearning.com/"),
            ("McMahan, B. et al. Communication-Efficient Learning of Deep Networks from Decentralized Data. AISTATS, 2017.", "https://arxiv.org/abs/1602.05629"),
            ("Li, L. et al. Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization. JMLR 18, 2018.", "https://jmlr.org/papers/v18/16-558.html"),
            ("scikit-learn User Guide", "https://scikit-learn.org/stable/user_guide.html"),
        ],
    },
    # -------------------------------------------------------- Neural Networks
    {
        "dir": "Neural_Networks",
        "title": "Neural Networks",
        "area": "ml",
        "status": "completed",
        "description": "From the artificial neuron to deep architectures: training and regularization, CNNs for vision, RNNs for sequences, autoencoders, attention, and practical work with PyTorch and Keras.",
        "about": """
<p>The course builds neural networks bottom-up. Unit 1 covers the neuron and the multilayer perceptron;
Unit 2 explains how networks are trained and kept from overfitting; Units 3 and 4 introduce the two
classic specialised architectures (convolutional and recurrent); Unit 5 surveys modern architectures;
and Unit 6 turns to frameworks, reproducibility and writing up research.</p>""",
        "units": [
            {"title": "Foundations of Neural Networks", "pages": [
                ("Notes/Class1.html", "From Neurons to Deep Learning", "Classification problems, end-to-end learning and the McCulloch–Pitts neuron.", "theory"),
                ("Notes/Class3.html", "Perceptrón Multicapa (MLP)", "Perceptron, MLP, cost functions, learning rate and architecture choice (notes in Spanish).", "theory"),
            ]},
            {"title": "Training and Improving Neural Networks", "pages": [
                ("Notes/Training_Neural_Networks.html", "Training Neural Networks", "Backpropagation, losses, optimizers, regularization, tuning and evaluation.", "theory"),
            ]},
            {"title": "Convolutional Neural Networks and Computer Vision", "pages": [
                ("Notes/CNNs.html", "Convolutional Neural Networks", "Image tensors, convolution, pooling, architectures, augmentation and transfer learning.", "theory"),
            ]},
            {"title": "Recurrent Neural Networks and Sequential Data", "pages": [
                ("Notes/RNNs.html", "Recurrent Neural Networks", "Hidden states, BPTT, vanishing gradients, LSTM, GRU and sequence models.", "theory"),
            ]},
            {"title": "Advanced Architectures", "pages": [
                ("Notes/Advanced_Architectures.html", "Advanced Neural Network Architectures", "Autoencoders, VAEs, GANs, attention and fine-tuning.", "theory"),
            ]},
            {"title": "Frameworks, Implementation and Research", "pages": [
                ("Notes/Frameworks_and_Practice.html", "Frameworks and Practice", "PyTorch, Keras, GPUs, saving and serving models, reproducible experiments.", "practice"),
                ("Notes/Paper_considerations.html", "Paper Writing Recommendations", "Structuring a research paper and its state of the art.", "reference"),
            ]},
        ],
        "projects": [
            "Implement a perceptron from scratch in NumPy and train it on a linearly separable dataset.",
            "Train an MLP classifier and compare it with logistic regression on the same features.",
            "Train a small CNN on CIFAR-10 and study the effect of data augmentation.",
            "Predict a univariate time series with an LSTM and compare it with a naive baseline.",
            "Fine-tune a pretrained ResNet on a small custom image dataset.",
        ],
        "references": [
            ("Goodfellow, I., Bengio, Y. & Courville, A. Deep Learning. MIT Press, 2016.", "https://www.deeplearningbook.org/"),
            ("Zhang, A., Lipton, Z. C., Li, M. & Smola, A. J. Dive into Deep Learning. Cambridge University Press, 2023.", "https://d2l.ai/"),
            ("PyTorch documentation", "https://pytorch.org/docs/stable/index.html"),
            ("Keras documentation", "https://keras.io/"),
        ],
    },
    # ------------------------------------------------------------------- NLP
    {
        "dir": "Natural_Language_Processing",
        "title": "Natural Language Processing",
        "area": "ml",
        "status": "completed",
        "description": "Linguistic foundations, text preprocessing and vectorization, statistical models, word embeddings, recurrent models, Transformers, large language models, semantic search and RAG.",
        "about": """
<p>The notes follow the historical and technical progression of NLP: linguistic structure first, then
symbolic and statistical representations of text, distributed representations (embeddings), neural
sequence models, attention and Transformers, and finally the large language models and retrieval
systems that are used to build applications today.</p>""",
        "units": [
            {"title": "Linguistic Foundations of NLP", "pages": [
                ("Notes/Introduction.html", "Introduction to NLP", "Perception, intelligence, the AI hierarchy and NLP tasks.", "theory"),
                ("Notes/Linguistic.html", "Linguistics and NLP Techniques", "Semantics, syntax, pragmatics and an overview of NLP methods.", "theory"),
                ("Notes/Semantic.html", "Semantic Roles and Text Corpora", "Thematic roles, voice, variation and corpora.", "theory"),
                ("Notes/Class4.html", "Homonyms and Lexical Ambiguity in LLMs", "How contextual models resolve, and fail to resolve, ambiguity.", "theory"),
            ]},
            {"title": "Text Preprocessing and Representation", "pages": [
                ("Notes/Class1.html", "Text Normalization and Representation", "Normalization, tokenization, stemming, lemmatization, BoW and TF-IDF.", "practice"),
                ("Notes/Class2.html", "Making Language Understandable to Machines", "Review of the preprocessing pipeline.", "practice"),
            ]},
            {"title": "Statistical NLP", "pages": [
                ("Notes/Statistical_NLP.html", "Statistical NLP and Classical Classifiers", "N-gram language models, perplexity, Naive Bayes, logistic regression and SVMs.", "theory"),
            ]},
            {"title": "Embeddings and Representation Learning", "pages": [
                ("Notes/Word_Embeddings.html", "Word Embeddings and Vector Semantics", "Distributional hypothesis, Word2Vec, GloVe, FastText and cosine similarity.", "theory"),
                ("Notes/Class3.html", "Generative AI and Variational Autoencoders", "Autoencoders, the VAE objective and the reparameterization trick.", "theory"),
            ]},
            {"title": "Neural Sequence Models", "pages": [
                ("Notes/Neural_NLP.html", "Neural Networks for NLP", "Embedding layers, recurrent encoders, seq2seq and neural machine translation.", "theory"),
            ]},
            {"title": "Attention, Transformers and Pretrained Models", "pages": [
                ("Notes/Transformers.html", "Attention and Transformers", "Self-attention, multi-head attention, positional encoding, BERT, GPT, T5 and fine-tuning.", "theory"),
            ]},
            {"title": "Large Language Models and Retrieval", "pages": [
                ("Notes/LLMs.html", "Large Language Models", "Training stages, scaling, context windows, decoding, open vs. commercial models and local inference.", "theory"),
                ("Notes/Semantic_Search_and_RAG.html", "Semantic Search and RAG", "Sentence embeddings, vector search, chunking, retrieval and grounded generation.", "practice"),
                ("Notes/NLP_Applications.html", "NLP Applications and Deployment", "Classification, NER, QA, summarization, evaluation and serving NLP models.", "practice"),
            ]},
        ],
        "projects": [
            "Traditional text classifier with TF-IDF features and logistic regression.",
            "Sentiment analysis with pretrained word embeddings.",
            "Fine-tune BERT for a text classification task.",
            "Semantic search over a document collection with sentence embeddings.",
            "Document question answering with a RAG pipeline and a local model served by Ollama.",
            "Deploy an NLP model behind a FastAPI endpoint in a Docker container.",
        ],
        "references": [
            ("Jurafsky, D. & Martin, J. H. Speech and Language Processing (3rd ed. draft).", "https://web.stanford.edu/~jurafsky/slp3/"),
            ("Vaswani, A. et al. Attention Is All You Need. NeurIPS, 2017.", "https://arxiv.org/abs/1706.03762"),
            ("NLTK documentation", "https://www.nltk.org/"),
            ("spaCy documentation", "https://spacy.io/usage"),
            ("Hugging Face documentation", "https://huggingface.co/docs"),
            ("Sentence Transformers documentation", "https://www.sbert.net/"),
        ],
    },
    # ------------------------------------------------------- Optimization
    {
        "dir": "Optimization_Methods",
        "title": "Optimization Methods",
        "area": "math",
        "status": "completed",
        "description": "Unconstrained and constrained nonlinear optimization (gradients, Hessians, descent methods, Lagrange multipliers) and linear and integer programming (simplex, two-phase, Big M, branch and bound, duality).",
        "about": """
<p>Unit 1 develops the calculus of optimization: optimality conditions from the gradient and the
Hessian, iterative descent methods for problems without constraints, and Lagrange multipliers for
equality-constrained problems. Unit 2 studies linear programs, where the feasible region is a
polyhedron, the simplex family of algorithms that walk its vertices, integer and binary variants solved
by branch and bound, and the primal–dual relationship.</p>""",
        "units": [
            {"title": "Nonlinear Optimization", "pages": [
                ("Unit_01/Class1.html", "Mathematical Background", "Problem formulation, gradients, Hessians, convexity and optimality conditions.", "theory"),
                ("Unit_01/Class2.html", "Numerical Methods for Unconstrained Optimization", "Line search, steepest descent, Newton and conjugate gradient methods.", "theory"),
                ("Unit_01/Class4.html", "Exercises: Unconstrained Problems", "Worked problems on critical points and classification.", "exercise"),
                ("Unit_01/Class5.html", "Lagrange Multipliers and Constrained Optimization", "Equality constraints, the Lagrangian and bordered Hessians.", "theory"),
                ("Unit_01/Class6.html", "Exercises: Constrained Problems", "Absolute extrema on closed regions.", "exercise"),
                ("Unit_01/Class7.html", "Exam Study Guide", "Review of Unit 1 methods and typical questions.", "reference"),
            ]},
            {"title": "Linear and Integer Programming", "pages": [
                ("Unit_02/Introduction_to_linear_p.html", "Introduction to Linear Programming", "Modelling, standard form, the graphical method and integer variables.", "theory"),
                ("Unit_02/Simplex.html", "The Simplex Method", "Basic feasible solutions, pivoting and optimality tests.", "theory"),
                ("Unit_02/Two_phases_Simplex.html", "Two-Phase Simplex Method", "Artificial variables and finding an initial feasible basis.", "theory"),
                ("Unit_02/Big_M.html", "Big M Method", "Penalising artificial variables in a single phase.", "theory"),
                ("Unit_02/Integer_problems.html", "Integer Programming", "Branch and bound for integer linear programs.", "theory"),
                ("Unit_02/Binary_Problems.html", "Binary Linear Programming", "0–1 decisions, logical constraints and branch and bound.", "theory"),
                ("Unit_02/Primal_dual.html", "Primal and Dual Linear Programs", "Constructing the dual, weak and strong duality, shadow prices.", "theory"),
            ]},
        ],
        "references": [
            ("Nocedal, J. & Wright, S. J. Numerical Optimization (2nd ed.). Springer, 2006.", None),
            ("Boyd, S. & Vandenberghe, L. Convex Optimization. Cambridge University Press, 2004.", "https://web.stanford.edu/~boyd/cvxbook/"),
            ("Hillier, F. S. & Lieberman, G. J. Introduction to Operations Research (11th ed.). McGraw-Hill, 2021.", None),
            ("SciPy optimize documentation", "https://docs.scipy.org/doc/scipy/reference/optimize.html"),
            ("PuLP documentation", "https://coin-or.github.io/pulp/"),
        ],
    },
    # ------------------------------------------------- Computer Architecture
    {
        "dir": "Computers_Architecture",
        "title": "Computer Architecture",
        "area": "systems",
        "status": "completed",
        "description": "From Boolean algebra and logic circuits to a working 8-bit CPU, then memory hierarchies, GPUs, pipelined and superscalar processors, and the components of a modern computer.",
        "about": """
<p>The course climbs the abstraction ladder from gates to systems. Units 1–2 build combinational and
sequential logic; Units 3–6 assemble those parts into a programmable 8-bit computer in the style of
Ben Eater's breadboard CPU (SAP-1); and Units 7–11 explain how real processors go faster with caches,
pipelines, parallel cores and GPUs.</p>""",
        "units": [
            {"title": "Number Systems, Boolean Algebra and Logic", "pages": [
                ("Notes/Digital_Logic.html", "Number Systems and Digital Logic", "Binary and hexadecimal, two's complement, Boolean laws, gates and Karnaugh maps.", "theory"),
            ]},
            {"title": "Digital Circuits", "pages": [
                ("Notes/Digital_Circuits.html", "Combinational and Sequential Circuits", "Adders, multiplexers, decoders, latches, flip-flops, counters and FSMs.", "theory"),
            ]},
            {"title": "Building an 8-Bit Computer", "pages": [
                ("Notes/Eight_Bit_Computer.html", "Clock, Bus, Registers and ALU", "The SAP-1 datapath: clock modules, tri-state bus, registers, ALU and flags.", "practice"),
                ("Notes/CPU_Control_and_Execution.html", "Memory, Control Unit and Program Execution", "RAM, program counter, instruction cycle, microcode, jumps and Turing completeness.", "practice"),
            ]},
            {"title": "Processor Organization and Memory", "pages": [
                ("Notes/Processor_Organization.html", "Processor Organization and I/O", "Datapath, addressing modes, assembly, stack and subroutines, interrupts, DMA and buses.", "theory"),
                ("Notes/Memory_Hierarchy.html", "Memory Hierarchy and Storage", "Locality, caches and mapping, coherence, virtual memory, DRAM and SSDs.", "theory"),
            ]},
            {"title": "Performance, Parallelism and Modern Systems", "pages": [
                ("Notes/Graphics_and_GPUs.html", "Graphics Hardware and GPUs", "VGA timing and framebuffers, GPU execution model, graphics pipeline and GPGPU.", "theory"),
                ("Notes/Advanced_Processors.html", "Advanced Processors and Modern Systems", "Pipelining, hazards, superscalar and out-of-order execution, multicore, RISC/CISC, PCIe and boot.", "theory"),
            ]},
        ],
        "projects": [
            "Simulate the digital circuits of Units 1–2 in Logisim Evolution or Digital.",
            "Build or simulate the 8-bit SAP-1 computer module by module.",
            "Write an emulator for the 8-bit CPU instruction set in Python or C++.",
            "Generate a VGA test pattern with counters and an EEPROM.",
            "Compare two real processors (for example an ARM laptop chip and an x86 desktop chip) using their published specifications.",
        ],
        "references": [
            ("Patterson, D. A. & Hennessy, J. L. Computer Organization and Design: The Hardware/Software Interface (RISC-V ed., 2nd ed.). Morgan Kaufmann, 2020.", None),
            ("Harris, S. & Harris, D. Digital Design and Computer Architecture (RISC-V ed.). Morgan Kaufmann, 2021.", None),
            ("Malvino, A. P. & Brown, J. A. Digital Computer Electronics (3rd ed.). McGraw-Hill, 1993 (origin of the SAP-1 design).", None),
            ("Ben Eater — Building an 8-bit breadboard computer", "https://eater.net/8bit"),
            ("Ben Eater — The world's worst video card", "https://eater.net/vga"),
        ],
    },
    # ------------------------------------------------------------ Networks
    {
        "dir": "Networks",
        "title": "Computer Networks",
        "area": "systems",
        "status": "completed",
        "description": "Internet history, layered architectures, the physical, link, network, transport and application layers, wireless networks, security, socket programming and distributed systems.",
        "about": """
<p>The notes are organised top-down by the TCP/IP model after two introductory units. Each layer page
states what the layer is responsible for, the protocols that implement it, and the data structures
(frames, packets, segments) it works with. The last pages cover security and the programming
interfaces used to build networked applications.</p>""",
        "units": [
            {"title": "Foundations", "pages": [
                ("Notes/Internet_History.html", "History and Governance of the Internet", "ARPANET, packet switching, TCP/IP, the Web and the bodies that set standards.", "theory"),
                ("Notes/Network_Fundamentals.html", "Network Fundamentals and Layered Models", "Network types, topologies, devices, switching, performance metrics, OSI and TCP/IP.", "theory"),
            ]},
            {"title": "The Protocol Stack", "pages": [
                ("Notes/Physical_and_Data_Link.html", "Physical and Data Link Layers", "Signals, encoding, media, Ethernet, MAC learning, ARP, CRC, VLANs and STP.", "theory"),
                ("Notes/Network_Layer.html", "Network Layer", "IPv4/IPv6, subnetting and CIDR, routing and routing protocols, ICMP, NAT and MTU.", "theory"),
                ("Notes/Transport_Layer.html", "Transport Layer", "Ports, TCP reliability, flow and congestion control, UDP and QUIC.", "theory"),
                ("Notes/Application_Layer.html", "Application Layer", "DNS, DHCP, HTTP versions, TLS, email, SSH and WebSockets.", "theory"),
            ]},
            {"title": "Modern Networks, Security and Programming", "pages": [
                ("Notes/Wireless_and_Modern_Networks.html", "Wireless and Modern Networks", "Wi-Fi, cellular, Bluetooth, IoT, SDN, CDNs and cloud networking.", "theory"),
                ("Notes/Network_Security.html", "Network Security", "CIA triad, cryptography, PKI, firewalls, VPNs, IDS/IPS and common attacks.", "theory"),
                ("Notes/Network_Programming.html", "Network Programming and Distributed Systems", "Python sockets, HTTP clients, diagnostics, Wireshark, RPC and message queues.", "practice"),
            ]},
        ],
        "projects": [
            "Design an IP addressing and subnetting plan for a small organisation with several departments.",
            "Configure a small LAN with VLANs in Cisco Packet Tracer and verify inter-VLAN routing.",
            "Capture and annotate a DNS lookup, a TCP handshake and an HTTPS request in Wireshark.",
            "Build a TCP chat server and a UDP echo service in Python.",
            "Implement a minimal HTTP/1.1 server that serves static files.",
        ],
        "references": [
            ("Kurose, J. F. & Ross, K. W. Computer Networking: A Top-Down Approach (8th ed.). Pearson, 2021.", None),
            ("Tanenbaum, A. S., Feamster, N. & Wetherall, D. Computer Networks (6th ed.). Pearson, 2021.", None),
            ("RFC Editor — Internet standards", "https://www.rfc-editor.org/"),
            ("Beej's Guide to Network Programming", "https://beej.us/guide/bgnet/"),
            ("Python socket documentation", "https://docs.python.org/3/library/socket.html"),
            ("Wireshark documentation", "https://www.wireshark.org/docs/"),
        ],
    },
    # ------------------------------------------- Introduction to Programming
    {
        "dir": "Introduction_to_programming",
        "title": "Introduction to Programming",
        "area": "software",
        "status": "completed",
        "description": "The history and theory behind computing, a working Python environment, control flow, functions, binary numbers, good practices and a first look at object-oriented programming.",
        "about": """
<p>A first programming course in Python. The notes start with where computers and the idea of
computation came from, set up a working environment, and then introduce the building blocks of every
program: values, conditions, loops and functions. The last note discusses writing code other people can
read and introduces classes through a chess example.</p>""",
        "units": [
            {"title": "Computing Foundations", "pages": [
                ("Notes/Foundations_of_Computing.html", "History and Foundations of Computing", "Mechanical calculators to stored-program computers, Turing machines and the origins of AI.", "theory"),
            ]},
            {"title": "Programming in Python", "pages": [
                ("Notes/Python_Environment.html", "Python Environment and First Programs", "Installing Python, virtual environments, VS Code, values, types and input/output.", "practice"),
                ("Notes/Control_Flow_and_Functions.html", "Control Flow and Functions", "Conditionals, for and while loops, functions, scope and binary operations.", "practice"),
                ("Notes/Good_Practices_and_OOP.html", "Good Practices and Object-Oriented Programming", "Style, testing and debugging, classes and objects, and a chess board model.", "practice"),
            ]},
        ],
        "references": [
            ("The Python Tutorial", "https://docs.python.org/3/tutorial/"),
            ("PEP 8 — Style Guide for Python Code", "https://peps.python.org/pep-0008/"),
            ("Downey, A. Think Python (3rd ed.). O'Reilly, 2024.", "https://allendowney.github.io/ThinkPython/"),
            ("Turing, A. M. On Computable Numbers, with an Application to the Entscheidungsproblem. Proc. London Math. Soc., 1936.", "https://doi.org/10.1112/plms/s2-42.1.230"),
            ("Visual Studio Code — Python tutorial", "https://code.visualstudio.com/docs/python/python-tutorial"),
        ],
    },
    # ------------------------------------------------ Advanced Programming
    {
        "dir": "Advance_Programming",
        "title": "Advanced Programming",
        "area": "software",
        "status": "completed",
        "description": "C++ for programmers who know Python: compilation, types and functions, memory and pointers, object-oriented design, templates and the STL, and modern C++ practices.",
        "about": """
<p>The course moves from Python to C++, a compiled language with explicit control over memory. The
emphasis is on the mental model behind the syntax: what the compiler does, where objects live, who owns
them, and how classes and templates let you build safe abstractions on top of raw memory.</p>""",
        "units": [
            {"title": "From Python to C++", "pages": [
                ("Notes/CPP_Foundations.html", "C++ Foundations", "Compilation, history, toolchain, types, operators, control flow and functions.", "practice"),
            ]},
            {"title": "Data and Memory", "pages": [
                ("Notes/Memory_and_Pointers.html", "Arrays, Structures, Pointers and Memory", "Arrays and strings, structs, pointers, references, dynamic allocation, stack and heap.", "theory"),
            ]},
            {"title": "Object-Oriented Programming", "pages": [
                ("Notes/OOP_in_CPP.html", "Object-Oriented Programming in C++", "Classes, constructors and destructors, RAII, inheritance, polymorphism and operator overloading.", "theory"),
            ]},
            {"title": "Generic Programming and the Standard Library", "pages": [
                ("Notes/Templates_and_STL.html", "Templates, the STL and Data Structures", "Templates, containers, iterators, algorithms, exceptions, linked lists and trees.", "practice"),
                ("Notes/Modern_CPP.html", "Files, Modules and Modern C++", "Streams, headers and namespaces, move semantics, smart pointers, concurrency and good practices.", "practice"),
            ]},
        ],
        "projects": [
            "A command-line inventory manager that reads and writes CSV files and uses std::vector and std::map.",
            "A templated dynamic array with the rule of five, tested against std::vector.",
            "A shape hierarchy with virtual functions and a polymorphic container of std::unique_ptr.",
            "A multithreaded word counter that splits a file across std::thread workers.",
        ],
        "references": [
            ("Stroustrup, B. A Tour of C++ (3rd ed.). Addison-Wesley, 2022.", None),
            ("cppreference.com — C++ reference", "https://en.cppreference.com/w/cpp"),
            ("C++ Core Guidelines", "https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines"),
            ("LearnCpp.com", "https://www.learncpp.com/"),
        ],
    },
    # ------------------------------------------------ Software Engineering
    {
        "dir": "Software_Engineering",
        "title": "Software Engineering",
        "area": "software",
        "status": "completed",
        "description": "What makes software engineering different from programming: quality attributes, process models and agile methods, requirements, design and architecture, testing and evolution.",
        "about": """
<p>Software engineering is about building software that keeps working, for many users, over many years,
by teams. The notes start with what software and its quality attributes are, then follow the life cycle:
choosing a process, finding out what to build, designing it, and verifying and maintaining it.</p>""",
        "units": [
            {"title": "Software and Its Qualities", "pages": [
                ("Notes/Class1.html", "From Code to Critical Infrastructure", "Software products, life cycles, licences and quality attributes.", "theory"),
            ]},
            {"title": "Process and Requirements", "pages": [
                ("Notes/Software_Processes.html", "Software Processes and Requirements", "Waterfall, incremental and agile models, Scrum, and requirements engineering.", "theory"),
            ]},
            {"title": "Design, Verification and Evolution", "pages": [
                ("Notes/Design_and_Testing.html", "Design, Testing and Evolution", "UML models, architecture patterns, SOLID, testing levels and maintenance.", "theory"),
            ]},
        ],
        "references": [
            ("Sommerville, I. Software Engineering (10th ed.). Pearson, 2016.", None),
            ("Pressman, R. S. & Maxim, B. R. Software Engineering: A Practitioner's Approach (9th ed.). McGraw-Hill, 2020.", None),
            ("The Scrum Guide (2020)", "https://scrumguides.org/scrum-guide.html"),
            ("SWEBOK Guide v4.0 — IEEE Computer Society", "https://www.computer.org/education/bodies-of-knowledge/software-engineering"),
        ],
    },
    # ---------------------------------------------------- Web Applications
    {
        "dir": "Web_Applications",
        "title": "Web Applications",
        "area": "software",
        "status": "completed",
        "description": "Front-end foundations (HTML, CSS, JavaScript, TypeScript, jQuery, Bootstrap), back-end development with APIs, databases and frameworks, and operations: Docker, CI/CD, scalability and quality.",
        "about": """
<p>The course covers the full stack of a web application. Unit 1 is about what runs in the browser,
Unit 2 about what runs on the server and how the two talk (HTTP APIs, databases, ORMs, version
control), and Unit 3 about shipping and operating the result: containers, pipelines, scaling and
quality assurance.</p>
<p>The course was assessed with a midterm (a small program and an exam), project work throughout the
term, and a final presentation; encryption was one of the suggested project topics.</p>""",
        "units": [
            {"title": "Front-End Foundations", "pages": [
                ("Unit_01/introduction.html", "Introduction to Web Applications", "Clients, servers, the browser and how a web page is delivered.", "theory"),
                ("Unit_01/html.html", "HTML", "Document structure, semantic elements, links, media and forms.", "practice"),
                ("Unit_01/css.html", "CSS", "Selectors, the cascade, the box model, Flexbox, Grid and responsive design.", "practice"),
                ("Unit_01/javascript.html", "JavaScript", "Language basics, the DOM, events and asynchronous code.", "practice"),
                ("Unit_01/typescript.html", "TypeScript", "Static types, interfaces, generics and compilation to JavaScript.", "practice"),
                ("Unit_01/jquery.html", "jQuery", "Selecting and manipulating the DOM, events and AJAX with jQuery.", "practice"),
                ("Unit_01/boostrap.html", "Bootstrap", "Grid system, utility classes and components.", "practice"),
            ]},
            {"title": "Back-End Development", "pages": [
                ("Unit_02/Github.html", "Git and GitHub", "Version control, branches, pull requests and collaboration.", "practice"),
                ("Unit_02/Databases.html", "Databases Review", "Relational databases and SQL for web applications.", "theory"),
                ("Unit_02/API.html", "APIs and HTTP", "REST vs. SOAP, URLs, HTTP methods and status codes, MIME types and webhooks.", "theory"),
                ("Unit_02/Back-End.html", "Back-End Development", "Server responsibilities, routing, persistence and ORMs.", "theory"),
                ("Unit_02/Backend_Frameworks.html", "Back-End Frameworks", "Express, Django, Flask, FastAPI and how to choose.", "theory"),
            ]},
            {"title": "Deployment and Operations", "pages": [
                ("Unit_03/Docker.html", "Docker", "Images, containers, Dockerfiles, volumes and Compose.", "practice"),
                ("Unit_03/CICD.html", "Continuous Integration and Delivery", "Pipelines, automated testing and deployment strategies.", "practice"),
                ("Unit_03/Scalability.html", "Scalability", "Vertical and horizontal scaling, load balancing, caching and data partitioning.", "theory"),
                ("Unit_03/Quality_factors.html", "Quality Factors and Testing Strategies", "Usability, performance, security and the testing pyramid.", "theory"),
            ]},
        ],
        "tools": [("Tools/HTML/index.html", "Interactive HTML reference", "A standalone page that demonstrates HTML elements live: text, lists, links, images, tables, forms and media.")],
        "references": [
            ("MDN Web Docs", "https://developer.mozilla.org/"),
            ("HTML Living Standard (WHATWG)", "https://html.spec.whatwg.org/"),
            ("TypeScript Handbook", "https://www.typescriptlang.org/docs/handbook/intro.html"),
            ("Fielding, R. T. Architectural Styles and the Design of Network-based Software Architectures (PhD thesis). UC Irvine, 2000.", "https://ics.uci.edu/~fielding/pubs/dissertation/top.htm"),
            ("Docker documentation", "https://docs.docker.com/"),
            ("GitHub Actions documentation", "https://docs.github.com/en/actions"),
        ],
    },
    # ---------------------------------------------------------- Mobile
    {
        "dir": "Mobile_Applications",
        "title": "Mobile Application Development",
        "area": "software",
        "status": "completed",
        "description": "Native Android development with Kotlin and Jetpack Compose: project setup, declarative UI and state, MVVM architecture, Room, networking, Firebase, device features, testing and release.",
        "about": """
<p>The course builds native Android applications the way Google currently recommends: Kotlin as the
language, Jetpack Compose for the user interface, and a layered MVVM architecture with Room for local
data and Retrofit or Firebase for remote data. Each note explains the concept, shows a minimal working
snippet, and lists the mistakes that usually appear the first time.</p>""",
        "units": [
            {"title": "Mobile Development and Kotlin", "pages": [
                ("Notes/Mobile_Development_Overview.html", "Mobile Development Overview", "Why mobile matters, Android and iOS, native vs. cross-platform, the Android ecosystem.", "theory"),
                ("Notes/Kotlin.html", "The Kotlin Language", "Syntax, null safety, collections, classes, sealed types, coroutines and Flow.", "practice"),
            ]},
            {"title": "Android Projects and User Interfaces", "pages": [
                ("Notes/Android_Project_Setup.html", "Android Studio and Project Structure", "Gradle, version catalogs, the manifest, app components and lifecycles.", "practice"),
                ("Notes/Jetpack_Compose.html", "Jetpack Compose", "Composables, layouts, modifiers, state, hoisting, theming and accessibility.", "practice"),
            ]},
            {"title": "Architecture and Data", "pages": [
                ("Notes/Architecture_and_Room.html", "Navigation, MVVM and Room", "Navigation Compose, ViewModels, repositories, Hilt, Room and DataStore.", "practice"),
                ("Notes/Networking_and_Firebase.html", "Networking and Firebase", "Retrofit, OkHttp, JSON, UI state for requests, Firebase Auth, Firestore and FCM.", "practice"),
            ]},
            {"title": "Device Features, Quality and Release", "pages": [
                ("Notes/Device_Features.html", "Files, Sensors and Background Work", "Storage, the Storage Access Framework, permissions, camera, location, sensors and WorkManager.", "practice"),
                ("Notes/Quality_and_Release.html", "Security, Testing and Release", "Secure storage, testing Compose, profiling, build variants, signing and Google Play.", "practice"),
            ]},
        ],
        "projects": [
            "Authentication and user profiles with Firebase Authentication.",
            "A notes or task application with Room, a ViewModel and a list screen.",
            "A cloud-synchronised application with Firestore and offline caching.",
            "A PDF reader and document manager using the Storage Access Framework.",
            "A complete application combining MVVM, Room, Retrofit and Firebase.",
        ],
        "references": [
            ("Android Developers documentation", "https://developer.android.com/"),
            ("Guide to app architecture", "https://developer.android.com/topic/architecture"),
            ("Jetpack Compose documentation", "https://developer.android.com/develop/ui/compose"),
            ("Kotlin documentation", "https://kotlinlang.org/docs/home.html"),
            ("Room persistence library", "https://developer.android.com/training/data-storage/room"),
            ("Firebase for Android", "https://firebase.google.com/docs/android/setup"),
        ],
    },
    # ------------------------------------------------------- Databases
    {
        "dir": "Databases",
        "title": "Databases",
        "area": "software",
        "status": "completed",
        "description": "Database design from requirements to tables (conceptual, logical and physical models), SQL with SQLite, and serving a database through FastAPI, Pydantic, an ORM and Docker.",
        "about": """
<p>Unit 1 follows the database design life cycle: requirements, a conceptual entity–relationship model,
a logical relational model and a physical schema. Unit 2 implements schemas and queries in SQLite.
Unit 3 connects the database to an application with Python, FastAPI and an ORM, and packages it with
Docker.</p>""",
        "units": [
            {"title": "Database Design", "pages": [
                ("Notes/Class1.html", "Introduction to Databases", "Data, information, DBMSs and why databases exist.", "theory"),
                ("Notes/Class2.html", "The Database Design Life Cycle", "From requirements to implementation and maintenance.", "theory"),
                ("Notes/Class3.html", "The Relational Model", "Relations, tuples, attributes, keys and integrity.", "theory"),
                ("Notes/Class4.html", "Conceptual Design", "Entities, relationships and ER diagrams.", "theory"),
                ("Notes/Class5.html", "Logical Design: Entities and Attributes", "Attribute types, keys and their representation.", "theory"),
                ("Notes/Class6.html", "Logical Design: Relationships", "Cardinality, participation and relationship mapping.", "theory"),
                ("Notes/Class7.html", "Physical Design: Overview", "Storage, indexes and performance decisions.", "theory"),
                ("Notes/Class8.html", "Physical Design: Entities to Tables", "Mapping entities and relationships to SQL tables.", "practice"),
            ]},
            {"title": "SQL with SQLite", "pages": [
                ("Notes/Class9.html", "SQLite: Databases, Tables and INSERT", "Creating databases and tables and inserting rows.", "practice"),
                ("Notes/Class10.html", "SQLite: SELECT, Queries and JOINs", "Filtering, sorting, aggregation and joins.", "practice"),
                ("Notes/Class11.html", "SQLite: UPDATE, DELETE, ALTER and DROP", "Modifying data and schemas safely.", "practice"),
            ]},
            {"title": "Databases in Applications", "pages": [
                ("Notes/Class12.html", "Python, FastAPI, Pydantic and ORM", "Exposing a database through a typed REST API.", "practice"),
                ("Notes/Class13.html", "Docker and Deployment", "Containerising the API and its database.", "practice"),
            ]},
        ],
        "references": [
            ("Elmasri, R. & Navathe, S. B. Fundamentals of Database Systems (7th ed.). Pearson, 2016.", None),
            ("Silberschatz, A., Korth, H. F. & Sudarshan, S. Database System Concepts (7th ed.). McGraw-Hill, 2019.", "https://db-book.com/"),
            ("SQLite documentation", "https://www.sqlite.org/docs.html"),
            ("FastAPI documentation", "https://fastapi.tiangolo.com/"),
            ("SQLAlchemy documentation", "https://docs.sqlalchemy.org/"),
        ],
    },
    # ------------------------------------------- Scientific Communication
    {
        "dir": "Scientific_communication",
        "title": "Scientific Communication",
        "area": "research",
        "status": "completed",
        "description": "Communication theory, research methods and types of research, scientific writing and citation, language and social media, rhetoric, presentations and posters.",
        "about": """
<p>The course treats science as something that is only finished once it has been communicated. Unit 1
covers communication models and research design, Unit 2 written communication (structure, citation,
dissemination channels), and Unit 3 oral and visual communication.</p>""",
        "units": [
            {"title": "Communication and Research", "pages": [
                ("Unit_01/Class2.html", "Communication: Concepts and Elements", "Communication models, elements, barriers and noise.", "theory"),
                ("Unit_01/Class3.html", "Scientific Communication in Context", "Why and to whom scientists communicate.", "theory"),
                ("Unit_01/Class4.html", "Research Methods", "The scientific method, hypotheses and variables.", "theory"),
                ("Unit_01/Class6.html", "Types of Research", "Basic vs. applied, qualitative vs. quantitative, and study designs.", "theory"),
            ]},
            {"title": "Written Communication and Dissemination", "pages": [
                ("Unit_01/Class5.html", "Scientific Dissemination", "Journals, conferences, outreach and open access.", "theory"),
                ("Unit_02/Citations.html", "Writing, References and Citations", "Paper structure, citation styles and avoiding plagiarism.", "practice"),
                ("Unit_02/Social_Media.html", "Use of Language and Social Media", "Register, clarity and communicating science online.", "theory"),
            ]},
            {"title": "Oral and Visual Communication", "pages": [
                ("Unit_03/Rethorical_speech.html", "Rhetoric and Speech", "Ethos, pathos, logos and the structure of a talk.", "theory"),
                ("Unit_03/Scientific_Presentations.html", "Scientific Presentations", "Planning, slide design and delivery.", "practice"),
                ("Unit_03/Scientific_Poster.html", "Scientific Posters", "Layout, hierarchy and poster sessions.", "practice"),
            ]},
        ],
        "references": [
            ("Day, R. A. & Gastel, B. How to Write and Publish a Scientific Paper (9th ed.). Cambridge University Press, 2022.", None),
            ("Alley, M. The Craft of Scientific Presentations (2nd ed.). Springer, 2013.", None),
            ("APA Style — references and citations", "https://apastyle.apa.org/style-grammar-guidelines/references"),
            ("IEEE Reference Guide", "https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/IEEE_Reference_Guide.pdf"),
        ],
    },
]
