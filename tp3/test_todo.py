from playwright.sync_api import sync_playwright

def test_todo_app():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demo.playwright.dev/todomvc")
        page.wait_for_selector("input.new-todo")

        
        page.fill("input.new-todo", "Acheter du café")
        page.keyboard.press("Enter")
        page.fill("input.new-todo", "Réviser les cours")
        page.keyboard.press("Enter")

        
        todos = page.locator("ul.todo-list li")
        assert todos.count() == 2, f"Nombre attendu : 2, obtenu : {todos.count()}"


        first_todo = todos.nth(0)
        first_todo.hover()
        first_todo.locator(".destroy").click()

        
        remaining_todos = page.locator("ul.todo-list li")
        assert remaining_todos.count() == 1
        assert remaining_todos.nth(0).inner_text() == "Réviser les cours"

        browser.close()