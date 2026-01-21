# Traceability Matrix

| Sprint | User Story                | Function Implemented | Test Case                                 | Git Tag |
| ------ | ------------------------- | -------------------- | ----------------------------------------- | ------- |
| 1      | Add book to library       | add_book()           | test_add_book_success                     | v0.1    |
| 1      | Prevent duplicate books   | add_book()           | test_add_duplicate_book_raises_error      | v0.1    |
| 2      | Borrow book               | borrow_book()        | test_borrow_available_book                | v0.2    |
| 2      | Prevent double borrow     | borrow_book()        | test_borrow_unavailable_book_raises_error | v0.2    |
| 2      | Return book               | return_book()        | test_return_book_updates_status           | v0.2    |
| 3      | Generate library report   | generate_report()    | test_report_contains_header               | v0.3    |
| 3      | Report contains book data | generate_report()    | test_report_contains_book_entry           | v0.3    |
