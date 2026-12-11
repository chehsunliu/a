use std::cmp::{max, min};
use std::collections::HashMap;
use std::io::Read;

const WAYPOINTS: &[u8] = b"oygbvr";

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_to_string(&mut buf)?;

    let mut weights: HashMap<u8, u8> = HashMap::new();
    for (i, v) in WAYPOINTS.iter().enumerate() {
        weights.insert(*v, i as u8);
    }

    let mut buf: Vec<u8> = buf.trim().bytes().collect();
    buf.sort_by(|a, b| weights[b].cmp(&weights[a]));
    println!("{}", solve(&buf));

    Ok(())
}

fn solve(ps: &Vec<u8>) -> i32 {
    let mut w_idx: usize = 0;
    let mut ans = 0;
    for &p in ps {
        while p != WAYPOINTS[w_idx] {
            w_idx = (w_idx + 1) % WAYPOINTS.len();
            ans += 1;
        }

        w_idx = (w_idx + 1) % WAYPOINTS.len();
        ans += 1;
    }
    ans
}
