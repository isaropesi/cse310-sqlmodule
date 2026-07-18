# Overview

As a software development student with an interest in data analysis and product management, I am learning SQL to manage and query relational databases effectively. This project is a Book/Movie Collection Manager that utilizes a Python script to interact with an SQLite database. It allows users to create, read, update, and delete (CRUD) records, while organizing items by genres using relational database tables.

This software serves to demonstrate my understanding of SQL relational databases. The purpose is to practice writing SQL statements such as `SELECT`, `INSERT`, `UPDATE`, and `DELETE`, as well as combining data from multiple tables using `JOIN` queries.

[Software Demo Video](https://youtu.be/c4ttuNSBnUM)

# Relational Database

The project uses SQLite3 as its relational database.

There are two primary tables in the database:
- `genres`: Contains an `id` (Primary Key) and a `name` for each genre.
- `items`: Contains an `id` (Primary Key), `title`, `type`, `year`, `rating`, `genre_id` (Foreign Key referencing `genres`), and `status`.

The relationship between the tables is a one-to-many relationship, where one genre can have many items associated with it.

# Development Environment

- Visual Studio Code
- Python 3.9.6
- SQLite3 (via Python's built-in `sqlite3` module)

# Useful Websites

* [W3Schools SQL Tutorial](https://www.w3schools.com/sql/)
* [Python sqlite3 Documentation](https://docs.python.org/3/library/sqlite3.html)
* [SQLite Documentation](https://www.sqlite.org/docs.html)
