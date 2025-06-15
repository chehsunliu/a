use std::cmp::{max, min};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    let (_, m) = buf.trim().split_once(' ').unwrap();
    let m = m.parse::<i32>().unwrap();
    buf.clear();

    std::io::stdin().read_line(&mut buf)?;
    let xs: Vec<i32> = buf
        .trim()
        .split_ascii_whitespace()
        .map(|s| s.parse::<i32>().unwrap())
        .collect();
    buf.clear();

    println!("{}", solve(&xs, m));

    Ok(())
}

fn solve(xs: &Vec<i32>, m: i32) -> i32 {
    f(xs, m, 0, 0)
}

fn f(xs: &Vec<i32>, m: i32, i: usize, prev_x: i32) -> i32 {
    if i == 0 {
        return if xs[i] == 0 {
            let mut count = 0;
            for j in 1..=m {
                count = (count + f(xs, m, i + 1, j)) % 1_000_000_007;
            }
            count
        } else {
            f(xs, m, i + 1, xs[i])
        }
    }
    
    if i == xs.len() {
        return 1;
    }

    if xs[i] == 0 {
        let mut count = 0;
        if prev_x - 1 > 0 {
            count = (count + f(xs, m, i + 1, prev_x - 1)) % 1_000_000_007;
        }
        count = (count + f(xs, m, i + 1, prev_x)) % 1_000_000_007;
        if prev_x <= m - 1 {
            count = (count + f(xs, m, i + 1, prev_x + 1)) % 1_000_000_007;
        }
        count
    } else {
        if xs[i].abs_diff(prev_x) > 1 {
            0
        } else {
            f(xs, m, i + 1, xs[i])
        }
    }
}
