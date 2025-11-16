def no_of_shelves(stud, capacity, book_per_stud):

    total_bookshelves = 0
    carry_books = 0
    for book in book_per_stud:
        total_book = book + carry_books
        total_shelves = total_book // capacity
        total_bookshelves += total_shelves
        carry_books = total_book % capacity
    return(total_bookshelves)

print(no_of_shelves(4,4,(5,7,8,10)))
print(no_of_shelves(3,5,(12, 6, 9)))

