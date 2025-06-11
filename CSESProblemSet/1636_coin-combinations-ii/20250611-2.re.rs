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
    // let mut dp: Vec<i32> = vec![0; target as usize + 1];
    // dp[0] = 1;
    // 
    // for w in 1..=target {
    //     for &coin in &coins {
    //         if w - coin < 0 {
    //             continue;
    //         }
    // 
    //         dp[w as usize] = (dp[w as usize] + dp[(w - coin) as usize]) % 1_000_000_007;
    //     }
    // }
    // 
    // dp[target as usize]
    let mut dp: Vec<Vec<Option<i32>>> = vec![vec![None; target as usize + 1]; coins.len()];
    f(0, &coins, target, &mut dp)
}

fn f(index: usize, coins: &Vec<i32>, target: i32, dp: &mut Vec<Vec<Option<i32>>>) -> i32 {
    if target == 0 {
        return 1;
    }
    if target < 0 || index >= coins.len() {
        return 0;
    }
    if let Some(count) = dp[index][target as usize] {
        return count;
    }
    
    let count = (f(index, coins, target - coins[index], dp) + f(index + 1, coins, target, dp)) % 1_000_000_007;
    dp[index][target as usize] = Some(count);
    count
}
