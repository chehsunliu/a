use std::cmp::min;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    let (_, target) = buf.trim().split_once(" ").unwrap();
    let target = target.parse::<i32>().unwrap();
    buf.clear();

    std::io::stdin().read_line(&mut buf)?;
    let mut coins = buf
        .trim()
        .split_ascii_whitespace()
        .map(|s| s.parse::<i32>().unwrap())
        .collect::<Vec<i32>>();

    coins.sort_by(|a, b| b.cmp(a));
    println!("{}", solve(coins, target));

    Ok(())
}

fn solve(coins: Vec<i32>, target: i32) -> i32 {
    let mut dp: Vec<Option<i32>> = vec![None; target as usize + 1];
    dp[0] = Some(0);

    for w in 1..=target {
        for &coin in &coins {
            if w - coin < 0 {
                continue;
            }

            if let Some(v) = dp[(w - coin) as usize] {
                if let Some(v0) = dp[w as usize] {
                    dp[w as usize] = Some(min(v0, v + 1));
                } else {
                    dp[w as usize] = Some(v + 1);
                }
            }
        }
    }

    dp[target as usize].unwrap_or(-1)
}
