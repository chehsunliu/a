use std::collections::{HashMap, HashSet};

enum Direction {
    Above,
    Below,
    Left,
    Right,
}

#[derive(Clone)]
enum Tile {
    Obstruction,
    DamagedTrace,
    Trace([bool; 4]), // above,below,left,right
}

impl Tile {
    fn from_char(c: char) -> Tile {
        match c {
            '#' => Tile::Obstruction,
            '|' => Tile::Trace([true, true, false, false]),
            '-' => Tile::Trace([false, false, true, true]),
            'F' => Tile::Trace([false, true, false, true]),
            '7' => Tile::Trace([false, true, true, false]),
            'L' => Tile::Trace([true, false, false, true]),
            'J' => Tile::Trace([true, false, true, false]),
            _ => Tile::DamagedTrace,
        }
    }

    fn is_wall(&self, d: Direction) -> bool {
        match &self {
            Tile::Obstruction => true,
            Tile::DamagedTrace => false,
            Tile::Trace(vs) => match d {
                Direction::Above => !vs[0],
                Direction::Below => !vs[1],
                Direction::Left => !vs[2],
                Direction::Right => !vs[3],
            },
        }
    }

    fn is_trace(&self, d: Direction) -> bool {
        match &self {
            Tile::Obstruction => false,
            Tile::DamagedTrace => false,
            Tile::Trace(vs) => match d {
                Direction::Above => vs[0],
                Direction::Below => vs[1],
                Direction::Left => vs[2],
                Direction::Right => vs[3],
            },
        }
    }
}

impl From<&Tile> for char {
    fn from(tile: &Tile) -> Self {
        match tile {
            Tile::Obstruction => '#',
            Tile::DamagedTrace => '.',
            Tile::Trace(ds) => {
                if ds[0] && ds[1] {
                    '|'
                } else if ds[2] && ds[3] {
                    '-'
                } else if ds[1] && ds[3] {
                    'F'
                } else if ds[1] && ds[2] {
                    '7'
                } else if ds[0] && ds[3] {
                    'L'
                } else if ds[0] && ds[2] {
                    'J'
                } else {
                    panic!("GG")
                }
            }
        }
    }
}

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let board = read_board()?;

    println!("{}", solve(board));

    Ok(())
}

fn solve(mut board: Vec<Vec<Tile>>) -> u64 {
    while deduce(&mut board) > 0 {}
    print_board(&board);
    estimate(&board)
}

fn estimate(board: &Vec<Vec<Tile>>) -> u64 {
    let mut ans = 0;
    for i in 0..board.len() - 2 {
        for j in 0..board[i].len() - 2 {
            let t = match char::from(&board[i + 1][j + 1]) {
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

fn deduce(board: &mut Vec<Vec<Tile>>) -> usize {
    let mut count = 0;

    for i in 0..board.len() {
        for j in 0..board[i].len() {
            if !matches!(board[i][j], Tile::DamagedTrace) {
                continue;
            }

            let tile: Tile = if board[i - 1][j].is_wall(Direction::Below)
                && board[i + 1][j].is_wall(Direction::Above)
            {
                Tile::from_char('-')
            } else if board[i - 1][j].is_wall(Direction::Below)
                && board[i][j - 1].is_wall(Direction::Right)
            {
                Tile::from_char('F')
            } else if board[i - 1][j].is_wall(Direction::Below)
                && board[i][j + 1].is_wall(Direction::Left)
            {
                Tile::from_char('7')
            } else if board[i + 1][j].is_wall(Direction::Above)
                && board[i][j - 1].is_wall(Direction::Right)
            {
                Tile::from_char('L')
            } else if board[i + 1][j].is_wall(Direction::Above)
                && board[i][j + 1].is_wall(Direction::Left)
            {
                Tile::from_char('J')
            } else if board[i][j - 1].is_wall(Direction::Right)
                && board[i][j + 1].is_wall(Direction::Left)
            {
                Tile::from_char('|')
            } else {
                Tile::DamagedTrace
            };

            if matches!(tile, Tile::Trace(_)) {
                board[i][j] = tile;
                count += 1;
                continue;
            }

            let tile: Tile = if board[i - 1][j].is_trace(Direction::Below)
                && board[i + 1][j].is_trace(Direction::Above)
            {
                Tile::from_char('|')
            } else if board[i - 1][j].is_trace(Direction::Below)
                && board[i][j - 1].is_trace(Direction::Right)
            {
                Tile::from_char('J')
            } else if board[i - 1][j].is_trace(Direction::Below)
                && board[i][j + 1].is_trace(Direction::Left)
            {
                Tile::from_char('L')
            } else if board[i + 1][j].is_trace(Direction::Above)
                && board[i][j - 1].is_trace(Direction::Right)
            {
                Tile::from_char('7')
            } else if board[i + 1][j].is_trace(Direction::Above)
                && board[i][j + 1].is_trace(Direction::Left)
            {
                Tile::from_char('F')
            } else if board[i][j - 1].is_trace(Direction::Right)
                && board[i][j + 1].is_trace(Direction::Left)
            {
                Tile::from_char('-')
            } else {
                Tile::DamagedTrace
            };

            if matches!(tile, Tile::Trace(_)) {
                board[i][j] = tile;
                count += 1;
            }
        }
    }

    count
}

fn read_board() -> std::io::Result<Vec<Vec<Tile>>> {
    let mut buf = String::new();
    let mut board: Vec<Vec<Tile>> = vec![vec![]];

    while std::io::stdin().read_line(&mut buf)? > 0 {
        let mut row = vec![Tile::from_char('#')];
        buf.trim()
            .chars()
            .for_each(|c| row.push(Tile::from_char(c)));
        row.push(Tile::from_char('#'));

        board.push(row);
        buf.clear();
    }

    let board_width = board[1].len();
    board[0] = vec![Tile::from_char('#'); board_width];
    board.push(vec![Tile::from_char('#'); board_width]);

    Ok(board)
}

fn print_board(board: &Vec<Vec<Tile>>) {
    for row in board {
        println!("{}", row.iter().map(|t| char::from(t)).collect::<String>());
    }
}
