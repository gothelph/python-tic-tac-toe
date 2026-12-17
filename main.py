"""Крестики-нолики для двух человек за одним компьютером."""

WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def show_board(board: list[str]) -> None:
    labels = [cell or str(index + 1) for index, cell in enumerate(board)]
    print("\n" + "\n---------\n".join(" | ".join(labels[i:i + 3]) for i in (0, 3, 6)))


def main() -> None:
    board = [""] * 9
    player = "X"
    print("Крестики-нолики. Введите номер свободной клетки или q для выхода.")
    while True:
        show_board(board)
        move = input(f"Ход {player}: ").strip().lower()
        if move == "q":
            break
        if move not in "123456789" or len(move) != 1:
            print("Введите номер клетки от 1 до 9.")
            continue
        index = int(move) - 1
        if board[index]:
            print("Эта клетка уже занята.")
            continue

        board[index] = player
        if any(board[a] == board[b] == board[c] == player for a, b, c in WINNING_LINES):
            show_board(board)
            print(f"Победил {player}!")
            break
        if all(board):
            show_board(board)
            print("Ничья.")
            break
        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nИгра завершена.")
