# Content for case studies, writing, research and experiments.
# Move an item from "planned" to a real page only once you have written it.

def planned(items, ordered=False):
    t = "ol" if ordered else "ul"
    return f"<{t}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{t}>"

def build(page, NAME, POSTS):
    posts = "".join(f'<article><h3><a href="{f}">{t}</a></h3><p>{s}</p></article>' for f, t, s, _ in POSTS)

    first = ["How production RAG systems actually work","Designing reliable document ingestion pipelines","How to evaluate RAG systems beyond retrieval accuracy","Understanding agent memory architectures","Building reliable tool execution for AI agents","Designing agent evaluation pipelines","Understanding Transformer inference from first principles","KV cache: memory, computation and trade-offs","Prefill, decode and continuous batching","Building a reproducible LLM inference benchmark"]
    later = [
        ("AI engineering and RAG", "Hybrid search · Conflicting information in knowledge bases · Chunking trade-offs · Evaluation datasets · Recall@K, MRR and NDCG · Observability · Citation verification"),
        ("Agent engineering", "Short-term and long-term memory · Multi-agent orchestration · State and checkpointing · Failure recovery · Human in the loop · Observability · Retries, timeouts and fallbacks"),
        ("LLM inference", "PagedAttention · GPU memory management · Quantization · Benchmarking vLLM · Speculative decoding · Tensor parallelism"),
        ("Backend and distributed systems", "Idempotency · Background workers · Backoff · Dead-letter queues · Transactions and isolation · Connection pooling · Rate limiters · Event-driven design · Task orchestration · Observability"),
    ]
    page("blog.html", f"Blog · {NAME}",
        '<h1>Blog</h1><p class="lead">Articles, notes and a record of what I’m learning.</p>' + posts
        + '<h2>Coming next</h2><p class="note">Planned articles, not yet written.</p>' + planned(first, True)
        + '<h2>Later topics</h2><ul>' + "".join(f"<li><strong>{a}:</strong> {b}</li>" for a, b in later) + "</ul>"
        + '<h2>Engineering opinions</h2><p class="note">My views on engineering decisions. First entry coming soon.</p>'
        + '<h2>Learning journal</h2><p class="note">What I’m studying week by week. First entry coming soon.</p>')

    cases = [
        ("ADIS: agentic site reliability", "An agentic system that monitors AI infrastructure, investigates issues and runs automated fixes such as resets. It reduced downtime by 15–18%.", "Python, LLM agents, tool calling, monitoring"),
        ("Ankohia: investment analytics", "Analytics for mutual fund managers, with real-time and batch market data pipelines, schema checks, duplicate detection and failure handling.", "Django, PostgreSQL, Kafka, PySpark, AWS Glue, Lambda and S3"),
        ("JRNL.com: high-scale web application", "End-to-end features for an application with 100,000+ users, including query and index tuning and Redis caching.", "Django, PostgreSQL, Redis, React"),
        ("PikaDecks: AI flashcards", "An Android app that generates flashcards from notes and schedules reviews with spaced repetition.", ""),
    ]
    page("case-studies.html", f"Case studies · {NAME}",
        '<h1>Case studies</h1><p class="lead">The problem, the design and the lessons behind my projects. Full write-ups are in progress.</p>'
        + "".join(f'<article><h3>{t}</h3><p>{d}</p>' + (f"<p><strong>Stack:</strong> {s}</p>" if s else "") + "</article>" for t, d, s in cases)
        + '<h2>Planned labs</h2><ul><li><strong>Inference Lab:</strong> model serving, KV cache, batching and benchmarks</li><li><strong>Agent Evaluation Lab:</strong> agent memory, tool reliability and evaluation</li></ul>')

    papers = [("Attention Is All You Need","1706.03762","Transformer architecture"),("Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks","2005.11401","RAG foundations"),("Lost in the Middle","2307.03172","Context use"),("FlashAttention","2205.14135","Memory-efficient attention"),("Efficient Memory Management for LLM Serving with PagedAttention","2309.06180","LLM serving"),("Training language models to follow instructions with human feedback","2203.02155","Human feedback (RLHF)")]
    page("research.html", f"Research · {NAME}",
        '<h1>Research notes</h1><p class="lead">Papers on my reading list. Notes will be linked as I write them.</p><h2>Reading list</h2><ul>'
        + "".join(f'<li><a href="https://arxiv.org/abs/{i}">{t}</a>: {w}</li>' for t, i, w in papers)
        + "</ul><h2>How I’ll write each note</h2>" + planned(["The problem","Earlier approaches","Main contribution","Method","Results","Limitations","My own experiment"], True))

    experiments = [("Neural network from scratch","Python implementation"),("Backpropagation","Maths and code"),("Mini Transformer","Working implementation"),("Vector search engine","Retrieval benchmark"),("Hybrid retrieval","Comparison report"),("Agent with persistent memory","Working repository"),("Agent evaluation","Evaluation results"),("vLLM benchmark","Latency and throughput report"),("Quantization","Quality and memory comparison"),("Distributed task queue","Failure and recovery tests")]
    page("experiments.html", f"Experiments · {NAME}",
        '<h1>Experiments</h1><p class="lead">Implementations and benchmarks I plan to build. Results will appear here once measured.</p><ul>'
        + "".join(f"<li><strong>{a}:</strong> {b} <span class=\"note\">(planned)</span></li>" for a, b in experiments) + "</ul>")
