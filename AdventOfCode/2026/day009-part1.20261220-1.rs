use std::collections::{HashMap, HashSet};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let board = read_board()?;

    println!("{}", solve(board));

    Ok(())
}

fn solve(mut board: Vec<Vec<char>>) -> u64 {
    while deduce(&mut board) > 0 {}
    print_board(&board);
    estimate(&board)
}

fn estimate(board: &Vec<Vec<char>>) -> u64 {
    let mut ans = 0;
    for i in 0..board.len() {
        for j in 0..board[i].len() {
            let t = match board[i][j] {
                '|' => 2,
                '-' => 3,
                'F' => 5,
                '7' => 7,
                'L' => 11,
                'J' => 13,
                _ => 0,
            };
            ans += t * (1 + i as u64 + j as u64 * 1000);
        }
    }
    ans
}

fn deduce(board: &mut Vec<Vec<char>>) -> usize {
    let mut count = 0;

    for i in 0..board.len() {
        for j in 0..board[i].len() {
            if board[i][j] != '.' {
                continue;
            }

            let is_walls = [
                i == 0
                    || board[i - 1][j] == 'L'
                    || board[i - 1][j] == 'J'
                    || board[i - 1][j] == '#'
                    || board[i - 1][j] == '-', // above
                i == board.len() - 1
                    || board[i + 1][j] == 'F'
                    || board[i + 1][j] == '7'
                    || board[i + 1][j] == '#'
                    || board[i + 1][j] == '-', // below
                j == 0
                    || board[i][j - 1] == '7'
                    || board[i][j - 1] == 'J'
                    || board[i][j - 1] == '#'
                    || board[i][j - 1] == '|', // left
                j == board[0].len() - 1
                    || board[i][j + 1] == 'L'
                    || board[i][j + 1] == 'F'
                    || board[i][j + 1] == '#'
                    || board[i][j + 1] == '|', // right
            ];

            let candidate: Option<char> = if is_walls[0] && is_walls[1] {
                Some('-')
            } else if is_walls[0] && is_walls[2] {
                Some('F')
            } else if is_walls[0] && is_walls[3] {
                Some('7')
            } else if is_walls[1] && is_walls[2] {
                Some('L')
            } else if is_walls[1] && is_walls[3] {
                Some('J')
            } else if is_walls[2] && is_walls[3] {
                Some('|')
            } else {
                None
            };

            if let Some(c) = candidate {
                board[i][j] = c;
                count += 1;
                continue;
            }

            let is_traces = [
                i > 0
                    && (board[i - 1][j] == '7' || board[i - 1][j] == 'F' || board[i - 1][j] == '|'), // above
                i < board.len() - 1
                    && (board[i + 1][j] == 'L' || board[i + 1][j] == 'J' || board[i + 1][j] == '|'), // below
                j > 0
                    && (board[i][j - 1] == 'L' || board[i][j - 1] == 'F' || board[i][j - 1] == '-'), // left
                j < board[0].len() - 1
                    && (board[i][j + 1] == 'J' || board[i][j + 1] == '7' || board[i][j + 1] == '-'), // right
            ];

            let candidate: Option<char> = if is_traces[0] && is_traces[1] {
                Some('|')
            } else if is_traces[0] && is_traces[2] {
                Some('J')
            } else if is_traces[0] && is_traces[3] {
                Some('L')
            } else if is_traces[1] && is_traces[2] {
                Some('7')
            } else if is_traces[1] && is_traces[3] {
                Some('F')
            } else if is_traces[2] && is_traces[3] {
                Some('-')
            } else {
                None
            };

            if let Some(c) = candidate {
                board[i][j] = c;
                count += 1;
            }
        }
    }

    count
}

fn read_board() -> std::io::Result<Vec<Vec<char>>> {
    let mut buf = String::new();
    let mut board: Vec<Vec<char>> = vec![];

    while std::io::stdin().read_line(&mut buf)? > 0 {
        board.push(buf.trim().chars().collect());
        buf.clear();
    }

    Ok(board)
}

fn print_board(board: &Vec<Vec<char>>) {
    for row in board {
        println!("{}", row.iter().collect::<String>());
    }
}
