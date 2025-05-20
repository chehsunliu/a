use std::cmp::Reverse;
use std::collections::{BinaryHeap, VecDeque};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    buf.clear();

    let mut map: Vec<Vec<char>> = vec![];
    while std::io::stdin().read_line(&mut buf)? != 0 {
        map.push(buf.trim().to_string().chars().collect());
        buf.clear();
    }

    let mut point_s = None;
    for i in 0..map.len() {
        for j in 0..map[0].len() {
            if map[i][j] == 'A' {
                point_s = Some((i, j));
                break;
            }
        }
        if point_s.is_some() {
            break;
        }
    }

    if let Some(s) = solve(map, point_s.unwrap()) {
        println!("YES");
        println!("{}", s.len());
        println!("{s}");
    } else {
        println!("NO");
    }

    Ok(())
}

fn solve(map: Vec<Vec<char>>, p: (usize, usize)) -> Option<String> {
    let mut heap = BinaryHeap::new();
    let mut visited = vec![vec![false; map[0].len()]; map.len()];

    heap.push(Reverse((0, (p.0 as i32, p.1 as i32), "".to_string())));

    while let Some(Reverse((d, p, s))) = heap.pop() {
        if p.0 < 0 || p.1 < 0 || p.0 >= map.len() as i32 || p.1 >= map[0].len() as i32 {
            continue;
        }

        if visited[p.0 as usize][p.1 as usize] || map[p.0 as usize][p.1 as usize] == '#' {
            continue;
        }

        if map[p.0 as usize][p.1 as usize] == 'B' {
            return Some(s);
        }

        visited[p.0 as usize][p.1 as usize] = true;
        let moves = vec![(1, 0, 'D'), (0, 1, 'R'), (-1, 0, 'U'), (0, -1, 'L')];
        for &(offset_0, offset_1, c) in moves.iter() {
            let mut s = s.clone();
            s.push(c);
            heap.push(Reverse((d + 1, (p.0 + offset_0, p.1 + offset_1), s)));
        }
    }

    None
}

// 5 8
// ########
// #.A#...#
// #.##.#B#
// #......#
// ########
