from typing import Optional
from sortedcontainers import SortedSet
import sys

sys.path.append(".")

from src.wikipedia_page import WikipediaPage


class WikipediaSurfer:
    max_options: Optional[int] = None

    def __init__(self, target_word: str) -> None:
        WikipediaPage.target_word = target_word
        
        while True:
            keyword = input("Enter a starting Wikipedia page keyword: ")
            try:
                self.root = WikipediaPage(keyword)
                break
            except ValueError as e:
                print(f"Error: {e}. Please try again.")
        
        self.current_page = self.root
        self.previous_pages: list[WikipediaPage] = []

    def list_options(self) -> str:
        message = "Please select an option:\n1: Quit\n"
        
        if self.previous_pages:
            message += "2: Go back to the previous page\n"
            start_num = 3
        else:
            start_num = 2
        
        links = self.current_page.links
        
        if self.max_options is not None and len(links) > self.max_options - (start_num - 1):
            num_to_show = self.max_options - (start_num - 1) - 1
            for i in range(num_to_show):
                message += f"{start_num + i}: {links[i]}\n"
            message += f"{start_num + num_to_show}: {links[-1]}\n"
        else:
            for i, link in enumerate(links):
                message += f"{start_num + i}: {link}\n"
        
        return message.rstrip()

    def get_user_choice(self) -> int:
        print(self.list_options())
        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                
                if choice == 1:
                    return choice
                
                if choice == 2:
                    if self.previous_pages:
                        return choice
                    elif len(self.current_page.links) > 0:
                        return choice
                
                if self.previous_pages:
                    start_num = 3
                else:
                    start_num = 2
                
                max_choice = start_num + len(self.current_page.links) - 1
                
                if start_num <= choice <= max_choice:
                    return choice
                
                print("Invalid choice. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def update_graph(self, choice: int) -> None:
        if choice == 1:
            return
        
        if choice == 2 and self.previous_pages:
            self.current_page = self.previous_pages.pop()
            return
        
        if self.previous_pages:
            start_num = 3
        else:
            start_num = 2
        
        if choice >= start_num:
            link_index = choice - start_num
            
            if 0 <= link_index < len(self.current_page.links):
                chosen_keyword = self.current_page.links[link_index]
                
                try:
                    new_page = WikipediaPage(chosen_keyword)
                    self.current_page.children.append(new_page)
                    self.previous_pages.append(self.current_page)
                    self.current_page = new_page
                except ValueError as e:
                    print(f"Error loading page: {e}")

    def interaction_loop(self) -> None:
        quit = False
        while not quit:
            self.display_page()
            choice = self.get_user_choice()
            quit = choice == 1
            self.update_graph(choice)

    def display_page(self) -> None:
        print(str(self.current_page))
    
    @property
    def webpages_so_far(self) -> SortedSet[WikipediaPage]:
        visited = SortedSet()
        
        def traverse(page: WikipediaPage) -> None:
            if page in visited:
                return
            visited.add(page)
            for child in page.children:
                traverse(child)
        
        traverse(self.root)
        return visited

    def __str__(self) -> str:
        pages = self.webpages_so_far
        keywords = [page.keyword for page in pages]
        return str(keywords)

    def __repr__(self) -> str:
        return str(self)


if __name__ == "__main__":
    surfer = WikipediaSurfer("effervescence")
    surfer.interaction_loop()
    print("\nWebpages visited:")
    print(surfer)
