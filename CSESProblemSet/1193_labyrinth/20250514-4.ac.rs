use std::cmp::Reverse;
use std::collections::BinaryHeap;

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

fn solve(map: Vec<Vec<char>>, p_start: (usize, usize)) -> Option<String> {
    let mut dist = vec![vec![i32::MAX; map[0].len()]; map.len()];
    let mut paths = vec![vec!['.'; map[0].len()]; map.len()];
    let mut heap = BinaryHeap::new();

    heap.push(Reverse((0, (p_start.0 as i32, p_start.1 as i32))));
    dist[p_start.0][p_start.1] = 0;
    paths[p_start.0][p_start.1] = 'A';

    while let Some(Reverse((d, p))) = heap.pop() {
        if map[p.0 as usize][p.1 as usize] == 'B' {
            return Some(construct_path(
                &paths,
                p_start,
                (p.0 as usize, p.1 as usize),
            ));
        }

        let moves = vec![(1, 0, 'D'), (0, 1, 'R'), (-1, 0, 'U'), (0, -1, 'L')];
        let d = d + 1;

        for &(offset_0, offset_1, c) in moves.iter() {
            let p = (p.0 + offset_0, p.1 + offset_1);
            if p.0 < 0 || p.1 < 0 || p.0 >= map.len() as i32 || p.1 >= map[0].len() as i32 {
                continue;
            }
            if map[p.0 as usize][p.1 as usize] == '#' {
                continue;
            }

            if dist[p.0 as usize][p.1 as usize] <= d {
                continue;
            }

            dist[p.0 as usize][p.1 as usize] = d;
            paths[p.0 as usize][p.1 as usize] = c;
            heap.push(Reverse((d, p)));
        }
    }

    None
}

fn construct_path(
    paths: &Vec<Vec<char>>,
    p_start: (usize, usize),
    p_end: (usize, usize),
) -> String {
    let mut p = p_end;
    let mut path = "".to_string();

    while p != p_start {
        let c = paths[p.0][p.1];
        path.push(c);
        match c {
            'U' => p = (p.0 + 1, p.1),
            'D' => p = (p.0 - 1, p.1),
            'R' => p = (p.0, p.1 - 1),
            'L' => p = (p.0, p.1 + 1),
            _ => unreachable!(),
        }
    }

    path.chars().rev().collect::<String>()
}

// 5 8
// ########
// #.A#...#
// #.##.#B#
// #......#
// ########
//
// YES
// 9
// L D D R R R R R U
