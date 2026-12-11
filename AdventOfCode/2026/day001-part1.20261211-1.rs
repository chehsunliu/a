use std::cmp::{max, min};
use std::collections::HashMap;
use std::io::Read;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_to_string(&mut buf)?;
    let ids: Vec<i32> = buf
        .trim()
        .split_ascii_whitespace()
        .map(|token| token.parse::<i32>().unwrap())
        .collect();

    println!("{}", solve(&ids));

    Ok(())
}

fn solve(ids: &Vec<i32>) -> i32 {
    let mut counts: HashMap<i32, i32> = HashMap::new();
    for id in ids {
        if !counts.contains_key(id) {
            counts.insert(*id, 0);
        }
        *counts.get_mut(id).unwrap() += 1;
    }

    let mut count_revs: Vec<(i32, i32)> = vec![];
    for (id, count) in counts {
        count_revs.push((count, id));
    }
    count_revs.sort_by(|a, b| b.0.cmp(&a.0));

    count_revs[0].1 * count_revs[1].1 * count_revs[2].1
}
