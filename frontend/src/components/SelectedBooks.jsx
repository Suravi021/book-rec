function SelectedBooks({
  title,
  books,
  removeBook,
}) {
  return (
    <div>
      <h3>{title}</h3>

      {books.map((book) => (
        <div
          key={book.book_id}
          style={{
            display: "flex",
            justifyContent:
              "space-between",
            marginBottom: "5px",
          }}
        >
          <span>{book.title}</span>

          <button
            onClick={() =>
              removeBook(book.book_id)
            }
          >
            Remove
          </button>
        </div>
      ))}
    </div>
  );
}

export default SelectedBooks;