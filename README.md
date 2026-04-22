# Sprint_4
1. `test_add_new_book_adds_book` — проверяет, что книга добавляется в словарь.
2. `test_add_new_book_name_length`  — проверяет добавление книг с именами разной длины (0, 40, 41 символов).
3. `test_set_book_genre`  — проверяет установку жанра: только если книга есть и жанр в списке.
4. `test_get_books_for_children_excludes_age_rating_genres` — проверяет, что книги с жанрами "Ужасы" и "Детективы" не попадают в список для детей.
5. `test_get_books_for_children_ignores_books_without_genre` — проверяет, что книги без жанра (`''`) не включаются в список для детей.
6. `test_add_book_in_favorites` — проверяет добавление в избранное: только если книга есть в `books_genre`, без дубликатов.
7. `test_delete_book_from_favorites` — проверяет удаление книги из избранного.
8. `test_get_books_with_specific_genre` — проверяет возврат списка книг по жанру.
9. `test_get_list_of_favorites_books` — проверяет возврат полного списка избранных книг.
10. `test_get_books_genre` — проверяет, что метод возвращает полный словарь `books_genre`.