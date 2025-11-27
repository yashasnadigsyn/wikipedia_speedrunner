from bs_scraper import get_wiki_urls
from word_embedder import get_similarity_scores, get_embeddings, configure_model
import numpy as np
from selenium import webdriver
import time

def get_title(url: str) -> str:
    return url.split("/wiki/")[-1].replace("_", " ")

def main(start_url: str, end_url: str, visualize: bool = False, model_type: str = "dynamic"):
    configure_model(model_type)
    target_title = get_title(end_url)
    print(f"Target: {target_title}")
    
    print("Computing target embedding...")
    target_embedding = get_embeddings([target_title])[0]
    
    current_url = start_url
    visited = set()
    steps = 0
    max_steps = 40
    
    driver = None
    if visualize:
        try:
            driver = webdriver.Chrome()
        except:
            try:
                driver = webdriver.Firefox()
            except:
                print("Could not initialize browser driver. Continuing without visualization.")
                driver = None

    try:
        while current_url != end_url and steps < max_steps:
            print(f"\nStep {steps}: Visiting {current_url}")
            
            if driver:
                driver.get(current_url)
                time.sleep(2)

            visited.add(current_url)
            
            links_data = get_wiki_urls(current_url)
            
            found_target = False
            for item in links_data:
                if item['url'] == end_url:
                    found_target = True
                    break
            
            if found_target:
                print(f"Found {end_url} in {steps+1} steps!")
                if driver:
                    driver.get(end_url)
                    time.sleep(5)
                return
                
            unvisited_data = [item for item in links_data if item['url'] not in visited]
            
            if not unvisited_data:
                print("Dead end or all links visited!")
                break
                
            if model_type == "static":
                texts_to_embed = [item['title'] for item in unvisited_data]
            else:
                texts_to_embed = [item['text_to_embed'] for item in unvisited_data]
            
            print(f"Computing embeddings for {len(unvisited_data)} links...")
            try:
                embeddings = get_embeddings(texts_to_embed)
            except Exception as e:
                print(f"Error computing embeddings: {e}")
                break
            
            scores = get_similarity_scores(target_embedding, embeddings)
            
            if not scores:
                print("No valid scores computed.")
                break
                
            best_idx = np.argmax(scores)
            best_score = scores[best_idx]
            best_item = unvisited_data[best_idx]
            
            print(f"Best link: {best_item['title']} (Score: {best_score:.4f})")
            current_url = best_item['url']
            steps += 1
            
        print(f"Failed to reach {end_url} after {steps} steps.")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    START = "https://en.wikipedia.org/wiki/Mitochondrion"
    END = "https://en.wikipedia.org/wiki/Adolf_Hitler"
    main(START, END, False, "dynamic")
