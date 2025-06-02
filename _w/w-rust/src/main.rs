use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    let n = buf.trim().parse::<i32>().unwrap();

    println!("{}", solve(n));

    Ok(())
}

fn solve(n: i32) -> i32 {
    f(n, &mut HashMap::new())
}

fn f(n: i32, dp: &mut HashMap<i32, i32>) -> i32 {
    if n == 0 {
        return 1;
    } else if n < 0 {
        return 0;
    }

    if let Some(count) = dp.get(&n) {
        return *count;
    }

    let mut count = 0;
    for v in 1..=6 {
        count = (count + f(n - v, dp)) % 1_000_000_007;
    }

    dp.insert(n, count);
    count
}
