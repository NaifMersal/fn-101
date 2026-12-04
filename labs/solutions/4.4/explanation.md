# Explanation

The list was created once when Python executed the class body. Both instances found that same class attribute, so appending through either instance changed the list that both returned. Creating the list inside the constructor gives each instance a separate list. The test adds an update through the first instance and checks the contents of each list, so it catches the original shared state.
