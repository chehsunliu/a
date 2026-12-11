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
    let mut trees = vec![];

    for i in 0..map.len() {
        for j in 0..map[0].len() {
            if map[i][j] == '#' {
                trees.push((i as i32, j as i32));
            }
        }
    }

    for a in 0..trees.len() {
        for b in a + 1..trees.len() {
            let t0 = trees[a];
            let t1 = trees[b];

            if t0.0 > t1.0 || t0.1 >= t1.1 {
                continue;
            }

            let diff_r = t1.0 - t0.0;
            let diff_c = t1.1 - t0.1;

            let t2 = (t0.0 + diff_c, t0.1 - diff_r);
            if t2.0 as usize >= map.len() || t2.1 < 0 || map[t2.0 as usize][t2.1 as usize] != '#' {
                continue;
            }

            let t3 = (t1.0 + diff_c, t1.1 - diff_r);
            if t3.0 as usize >= map.len() || t3.1 < 0 || map[t3.0 as usize][t3.1 as usize] != '#' {
                continue;
            }

            ans += 1
        }
    }

    ans
}
