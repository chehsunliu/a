use std::cmp::{max, min};
use std::collections::HashMap;
use std::io::Read;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();
    let mut map: Vec<Vec<char>> = vec![];

    while std::io::stdin().read_line(&mut buf)? > 0 {
        map.push(buf.trim().chars().collect());
        buf.clear();
    }

    println!("{}", solve(map));

    Ok(())
}

fn solve(map: Vec<Vec<char>>) -> i32 {
    let mut ans = 0;

    for i in 0..map.len() {
        let mut trees = vec![];
        for j in 0..map[0].len() {
            if map[i][j] == '#' {
                trees.push(j);
            }
        }

        for x in 0..trees.len() {
            for y in (x + 1)..trees.len() {
                let d = trees[y] - trees[x];

                if i + d < map.len() && map[i + d][trees[y]] == '#' && map[i + d][trees[x]] == '#' {
                    ans += 1;
                }
            }
        }
    }

    ans
}
