# Local embeddings and RAG / Embeddings e RAG locais

## EN

A dependency-free Python experiment with an actual HTTP embedding/chat adapter for a locally running OpenAI-compatible model server. It embeds six bilingual synthetic documents, retrieves with cosine similarity and deterministic tie-breaking, sends only retrieved snippets to the chat model and validates structured citations. The program refuses non-loopback URLs, credentials in URLs, proxies and redirects; it does not download models or accept private files. The server itself is outside the program's trust boundary: use only a local, offline server configured by the operator. No API key or external provider required by this adapter.

- Contract tests: `python3 -m unittest discover -s lab/rag-local -v` (synthetic stub on loopback; no model inference).
- Real local experiment: start your reviewed local model server with both models available, then run `python3 lab/rag-local/rag.py --base-url http://127.0.0.1:1234 --embedding-model YOUR_EMBEDDING_ID --chat-model YOUR_CHAT_ID`. Model IDs and port are placeholders; no download or provider is prescribed.
- Output: model IDs as requested, indexing/retrieval/generation wall-clock measurements, recall@3, MRR@3, retrieved IDs and generated answers. Record exact model artifact/version, hardware, runtime and configuration separately before reporting real results. Local cost is not measured. Citation membership is not factual entailment. The fixture is small, authored for demonstration, not independent evaluation. No actual-model quality, production latency, safety or cost claim until separately validated.

## PT-BR

Experimento Python sem dependências extras, com adaptador HTTP real para servidor local compatível com a API OpenAI. Gera embeddings de seis documentos sintéticos bilíngues, recupera por cosseno com desempate determinístico, envia apenas os trechos recuperados ao modelo de chat e valida citações estruturadas. Recusa URLs fora do loopback, credenciais na URL, proxies e redirecionamentos; não baixa modelos nem aceita arquivos privados. O servidor está fora da fronteira de confiança do programa: use apenas um servidor local e offline configurado pelo operador. O adaptador não exige chaves ou provedor externo.

- Testes de contrato: `python3 -m unittest discover -s lab/rag-local -v` (stub sintético no loopback; sem inferência de modelo).
- Experimento real: inicie servidor local revisado com ambos os modelos e execute o comando da seção EN, substituindo porta e identificadores. Nenhum download ou provedor é prescrito.
- Saída: identificadores solicitados dos modelos, tempos de indexação/recuperação/geração, recall@3, MRR@3, IDs recuperados e respostas geradas. Registre artefato/versão exatos, hardware, runtime e configuração antes de publicar resultados reais. Custo local não medido. Citação válida por pertencimento não comprova a resposta. Corpus pequeno, autoral e demonstrativo; não é avaliação independente. Sem alegações sobre qualidade de modelo real, latência de produção, segurança ou custo até validação separada.
