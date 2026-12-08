# Local embeddings and RAG / Embeddings e RAG locais

## EN

A dependency-free Python experiment with an actual HTTP embedding/chat adapter for a locally running OpenAI-compatible model server. It embeds six bilingual synthetic documents, retrieves with cosine similarity and deterministic tie-breaking, sends only retrieved snippets to the chat model and validates structured citations. The program refuses non-loopback URLs, credentials in URLs, proxies and redirects; it does not download models or accept private files. The server itself is outside the program's trust boundary: use only a local, offline server configured by the operator. No API key or external provider required by this adapter.

- Contract tests: `python3 -m unittest discover -s lab/rag-local -v` (synthetic stub on loopback; no model inference).
- Real local experiment: start your reviewed local model server with both models available, then run `python3 lab/rag-local/rag.py --base-url http://127.0.0.1:1234 --embedding-model YOUR_EMBEDDING_ID --chat-model YOUR_CHAT_ID`. For CPU-bound inference, optionally use `--timeout-seconds 180` (valid range 1–300; default 60). The socket timeout applies to each local HTTP operation, not to the whole benchmark. A timeout fails the run explicitly; no automatic replay or partial success claim. Model IDs and port are placeholders; no download or provider is prescribed.
- Output: model IDs as requested, indexing/retrieval/generation wall-clock measurements, recall@3, MRR@3, retrieved IDs and generated answers. Record exact model artifact/version, hardware, runtime and configuration separately before reporting real results. Local cost is not measured. Citation membership is not factual entailment. The fixture is small, authored for demonstration, not independent evaluation. No actual-model quality, production latency, safety or cost claim until separately validated. The selected socket timeout is included in the report.

## PT-BR

Experimento Python sem dependências extras, com adaptador HTTP real para servidor local compatível com a API OpenAI. Gera embeddings de seis documentos sintéticos bilíngues, recupera por cosseno com desempate determinístico, envia apenas os trechos recuperados ao modelo de chat e valida citações estruturadas. Recusa URLs fora do loopback, credenciais na URL, proxies e redirecionamentos; não baixa modelos nem aceita arquivos privados. O servidor está fora da fronteira de confiança do programa: use apenas um servidor local e offline configurado pelo operador. O adaptador não exige chaves ou provedor externo.

- Testes de contrato: `python3 -m unittest discover -s lab/rag-local -v` (stub sintético no loopback; sem inferência de modelo).
- Experimento real: inicie servidor local revisado com ambos os modelos e execute o comando da seção EN, substituindo porta e identificadores. Em CPU lenta, use opcionalmente `--timeout-seconds 180` (1–300; padrão 60). O timeout de socket se aplica a cada operação HTTP local, não ao benchmark inteiro. Um timeout interrompe a execução explicitamente, sem repetição automática nem alegação de sucesso parcial. Nenhum download ou provedor é prescrito.
- Saída: identificadores solicitados dos modelos, tempos de indexação/recuperação/geração, recall@3, MRR@3, IDs recuperados e respostas geradas. Registre artefato/versão exatos, hardware, runtime e configuração antes de publicar resultados reais. Custo local não medido. Citação válida por pertencimento não comprova a resposta. Corpus pequeno, autoral e demonstrativo; não é avaliação independente. Sem alegações sobre qualidade de modelo real, latência de produção, segurança ou custo até validação separada.

## Recorded local experiment / Experimento local registrado — 2026-12-08 (UTC)

Code and fixture revision: `291f4069fd99c7c56067b8b281cb92b1485f75e4`. Workstation with Intel Core i5-10210U, 8 logical CPUs, approximately 16 GB RAM, CPU inference (GPU off), LM Studio CLI commit `71bd99c`, context length 2048, one chat prediction at a time. Already installed GGUF artifacts, no download: `NousResearch/Hermes-3-Llama-3.1-8B-GGUF/Hermes-3-Llama-3.1-8B.Q4_K_M.gguf` and `nomic-ai/nomic-embed-text-v1.5-GGUF/nomic-embed-text-v1.5.Q4_K_M.gguf`. Loopback server only, synthetic dataset, temperature 0 and max 250 generated tokens as implemented, 180-second per-operation socket timeout. Original 60-second attempt failed during generation; no retry within a request. Second experiment completed all six queries; server stopped and temporary model loads unloaded afterward. Contract tests: 5/5.

| Query | Relevant document rank | Citation | Retrieval (ms) | Generation (s) |
|---|---:|---|---:|---:|
| q1 | 1 | money | 120.28 | 58.45 |
| q2 | 1 | stock | 127.78 | 48.21 |
| q3 | 1 | security | 133.33 | 51.73 |
| q4 | 1 | migration | 130.89 | 38.69 |
| q5 | 2 | isolation | 136.81 | 51.92 |
| q6 | 1 | resilience | 125.67 | 48.21 |

Indexing: 1258.71 ms; Recall@3: 1.0; MRR@3: 0.9167; valid retrieved citation IDs: 6/6; all six cited the annotated relevant document and responses were manually checked against the synthetic evidence. Total process time including preparation/model load/cleanup: 314.86 s. This is one run, not an independent benchmark, production latency or general accuracy claim; no abstention evaluation, cost measurement, artifact checksum verification or comparative model study. The exact artifact filenames and runtime CLI commit are recorded; no claim of identical results across hardware. The evaluation wrapper logged each generation without modifying retrieval or response validation. Evidence in PR #14.

**PT-BR:** execução real em CPU, seis documentos e seis perguntas sintéticas bilíngues; recuperação correta no top 3 em 6/6, cinco resultados relevantes em primeiro lugar, citações válidas em 6/6. Tempo de geração de 38,69 a 58,45 s por pergunta. Resultado restrito a esta amostra e a esta execução, sem estimativa de custo, desempenho em produção ou generalização de qualidade. O servidor temporário foi encerrado após o teste.
