import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()

# --- 1. 
def test_add_new_book_adds_book(collector):
    collector.add_new_book("Гарри Поттер")
    assert "Гарри Поттер" in collector.get_books_genre()

# --- 2.  
@pytest.mark.parametrize("name, expected_in_dict", [
    ("", False),           
    ("A" * 40, True),      
    ("A" * 41, False),     
    ("Гарри Поттер", True), 
])
def test_add_new_book_name_length(collector, name, expected_in_dict):
    collector.add_new_book(name)
    assert ("Гарри Поттер" in collector.get_books_genre()) == expected_in_dict if name == "Гарри Поттер" else (name in collector.get_books_genre()) == expected_in_dict

# --- 3. 
@pytest.mark.parametrize("book_name, genre, expected_genre", [
    ("Гарри Поттер", "Фантастика", "Фантастика"),     
    ("Неизвестная книга", "Фантастика", ""),          
    ("Гарри Поттер", "Роман", ""),                    
    ("Гарри Поттер", "", ""),                         
])
def test_set_book_genre(collector, book_name, genre, expected_genre):
    if book_name != "Неизвестная книга":
        collector.add_new_book(book_name)
    collector.set_book_genre(book_name, genre)
    assert collector.get_book_genre(book_name) == expected_genre

# --- 4. 
def test_get_books_for_children_excludes_age_rating_genres(collector):
    collector.add_new_book("Ужасы в лесу")
    collector.add_new_book("Мультфильм про кота")
    collector.set_book_genre("Ужасы в лесу", "Ужасы")
    collector.set_book_genre("Мультфильм про кота", "Мультфильмы")
    assert collector.get_books_for_children() == ["Мультфильм про кота"]

# --- 5. 
def test_get_books_for_children_ignores_books_without_genre(collector):
    collector.add_new_book("Книга без жанра")
    assert collector.get_books_for_children() == []

# --- 6. 
@pytest.mark.parametrize("book_name, should_be_in_favorites", [
    ("Гарри Поттер", True),   
    ("Неизвестная книга", False),  
    ("Гарри Поттер", True),   
])
def test_add_book_in_favorites(collector, book_name, should_be_in_favorites):
    if book_name == "Гарри Поттер":
        collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    collector.add_book_in_favorites(book_name)  
    assert (book_name in collector.get_list_of_favorites_books()) == should_be_in_favorites

# --- 7. 
def test_delete_book_from_favorites_removes_book(collector):
    collector.add_new_book("Гарри Поттер")
    collector.add_book_in_favorites("Гарри Поттер")
    collector.delete_book_from_favorites("Гарри Поттер")
    assert "Гарри Поттер" not in collector.get_list_of_favorites_books()

# --- 8.
def test_get_books_with_specific_genre_returns_correct_list(collector):
    collector.add_new_book("Гарри Поттер")
    collector.add_new_book("Властелин колец")
    collector.add_new_book("Убийство в Восточном экспрессе")
    collector.set_book_genre("Гарри Поттер", "Фантастика")
    collector.set_book_genre("Властелин колец", "Фантастика")
    collector.set_book_genre("Убийство в Восточном экспрессе", "Детективы")
    assert collector.get_books_with_specific_genre("Фантастика") == ["Гарри Поттер", "Властелин колец"]

# --- 9. 
def test_get_list_of_favorites_books_returns_full_list(collector):
    collector.add_new_book("Гарри Поттер")
    collector.add_new_book("Властелин колец")
    collector.add_book_in_favorites("Гарри Поттер")
    collector.add_book_in_favorites("Властелин колец")
    assert collector.get_list_of_favorites_books() == ["Гарри Поттер", "Властелин колец"]

# --- 10. 
def test_get_books_genre_returns_complete_dict(collector):
    collector.add_new_book("Гарри Поттер")
    collector.add_new_book("Властелин колец")
    collector.set_book_genre("Гарри Поттер", "Фантастика")
    assert collector.get_books_genre() == {"Гарри Поттер": "Фантастика", "Властелин колец": ""}