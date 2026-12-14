from rag_tool import rag_pipeline

answer = rag_pipeline(
    "ArtOfWar.pdf","what is the theme of book?"
)

print(answer)