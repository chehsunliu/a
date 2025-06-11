use std::cmp::min;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    let (_, target) = buf.trim().split_once(" ").unwrap();
    let target = target.parse::<i32>().unwrap();
    buf.clear();

    std::io::stdin().read_line(&mut buf)?;
    let coins = buf
        .trim()
        .split_ascii_whitespace()
        .map(|s| s.parse::<i32>().unwrap())
        .collect::<Vec<i32>>();

    println!("{}", solve(coins, target));

    Ok(())
}

fn solve(coins: Vec<i32>, target: i32) -> i32 {
    let mut dp: Vec<Vec<i32>> = vec![vec![0; target as usize + 1]; coins.len()];

    for i in 0..coins.len() {
        for w in 0..=target {
            if w == 0 {
                dp[i][w as usize] = 1;
                continue;
            }
            let v1 = if i >= 1 { dp[i - 1][w as usize] } else { 0 };
            let v2 = if w >= coins[i] {
                dp[i][(w - coins[i]) as usize]
            } else {
                0
            };
            dp[i][w as usize] = (v1 + v2) % 1_000_000_007;
        }
    }

    dp[coins.len() - 1][target as usize]
}

/*
f(?, ?) = 0
f(?, 0) = 1
f(0, 2) = 1
f(0, 4) = 1
f(1, 0) =

for i in range(len(coins)):
    for w in range(target + 1):
        dp[i][w] = dp[i - 1][w] + dp[i][w - coins[i]]

--

f(index, w) =   f(index - 1, w)
              + f(index, w - coins[index)

          0  1  2
coins = { 2, 3, 5 }
target = 5

f(2, 5) = f(2, 0) v
          f(1, 5)
f(1 ,5) = f(1, 2)
          f(0, 5)
f(1, 2) = f(1, -1)
          f(0, 2)
f(0, 5) = f(0, 3) -> f(0, 1) -> f(0, -1)
f(0, 2) = f(0, 0) v

*/
