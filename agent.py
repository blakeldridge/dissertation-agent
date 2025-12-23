from tools import pdf_reader, research, memory

def pipeline(query:str):
    search_terms = research.search_term_generator(query)
    
    all_papers = []
    for term in search_terms:
        papers = research.search_papers(term, limit=3)
        all_papers += papers

    filtered_papers = research.filter_papers(all_papers, 10)

    for paper in filtered_papers:
        content = pdf_reader.read_paper(paper["pdf_url"])
        memory.save_paper(content)

if __name__ == "__main__":
    query = input("Enter a prompt : ")
    pipeline(query)