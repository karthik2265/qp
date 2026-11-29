import pykx as kx
from sentence_transformers import SentenceTransformer

q = kx.q

q('d: ("I*"; enlist ",") 0: `:logfile.csv')

texts = [t.decode() for t in q('d`text').py()]

model = SentenceTransformer('paraphrase-MiniLM-L3-v2')
embeddings = model.encode(texts)

q['embeddings'] = embeddings
q('d: update embedding: embeddings from d')

# encode the query phrase and pass to q
q['query_vec'] = model.encode("rescue search mission")

# flat search: returns (distances; indices)
q('.ai: use `kx.ai')
q('embs: `real$ d`embedding')
q('res: .ai.flat.search[embs; `real$ query_vec; 5; `L2]')
# fetch the matching rows using the returned indices
q('show first res')
matches = q('d (last res)')
print(matches)
