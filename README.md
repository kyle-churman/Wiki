# Wiki 

A Wikipedia-like online encyclopedia.

##  How to Run Wiki

1. **Download the project from GitHub**  
   - Click the **Code** button on the GitHub repository page and choose **Download ZIP**, then extract the files.  
   - Alternatively, use Git to clone the repository:  
     ```bash
     git clone <your-repo-url>
     ```
     Then `cd` into the project folder:  
     ```bash
     cd CS50W-Final/capstone
     ```

2. **Make sure Python and Django are installed**  
   - This project runs on Django, so make sure it is installed.

3. **Start the app and open it in your browser**  
   - Run:  
     ```bash
     python manage.py runserver
     ```
   - After running the command, a link will appear in the terminal (usually something like `http://127.0.0.1:8000/`). Click that link to open the application in your browser.
   *Note that CTRL + C will quit the server.*



# Wiki Encyclopedia CS50W Requirements
- https://cs50.harvard.edu/web/projects/1/wiki/

## Entry Page
- Visiting `/wiki/TITLE`, where `TITLE` is the title of an encyclopedia entry, should render a page that displays the contents of that encyclopedia entry.
- The view should get the content of the encyclopedia entry by calling the appropriate util function.
- If an entry is requested that does not exist, the user should be presented with an error page indicating that their requested page was not found.
- If the entry does exist, the user should be presented with a page that displays the content of the entry.
- The title of the page should include the name of the entry.

---

## Index Page
- Update `index.html` such that, instead of merely listing the names of all pages in the encyclopedia, users can click on any entry name to be taken directly to that entry page.

---

## Search
- Allow the user to type a query into the search box in the sidebar to search for an encyclopedia entry.
- If the query matches the name of an encyclopedia entry, the user should be redirected to that entry’s page.
- If the query does not match the name of an encyclopedia entry:
  - The user should be taken to a search results page.
  - The page should display a list of all encyclopedia entries that have the query as a substring.
    - Example: If the query is `ytho`, then `Python` should appear in the results.
- Clicking on any entry name in the results should take the user to that entry’s page.

---

## New Page
- Clicking **"Create New Page"** in the sidebar should take the user to a page where they can create a new encyclopedia entry.
- Users should be able to:
  - Enter a title for the page.
  - Enter Markdown content in a textarea.
- Users should be able to click a button to save the new page.
- When saving:
  - If an entry already exists with the same title, show an error message.
  - Otherwise:
    - Save the entry to disk.
    - Redirect the user to the new entry’s page.

---

## Edit Page
- On each entry page, users should be able to click a link to edit the page.
- The edit page should:
  - Contain a textarea pre-populated with the existing Markdown content.
- Users should be able to save changes.
- After saving:
  - Redirect back to the updated entry page.

---

## Random Page
- Clicking **"Random Page"** in the sidebar should take the user to a random encyclopedia entry.

---

## Markdown to HTML Conversion
- On each entry page:
  - Convert Markdown content to HTML before displaying it.
- You may use the `python-markdown2` package:
  ```bash
  pip3 install markdown2