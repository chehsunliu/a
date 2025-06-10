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
    let mut dp: Vec<Vec<Option<i32>>> = vec![vec![None; 1_000_001]; coins.len()];
    f(0, target, &coins, &mut dp)
}

fn f(index: usize, target: i32, coins: &Vec<i32>, dp: &mut Vec<Vec<Option<i32>>>) -> i32 {
    if target == 0 {
        return 0;
    }
    if target < 0 || index >= coins.len() {
        return -1;
    }
    if let Some(v) = dp[index][target as usize] {
        return v;
    }

    let v1 = f(index, target - coins[index], coins, dp);
    let v2 = f(index + 1, target, coins, dp);

    let ans = if v1 < 0 && v2 < 0 {
        -1
    } else if v1 < 0 {
        v2
    } else if v2 < 0 {
        v1 + 1
    } else {
        min(v1 + 1, v2)
    };

    dp[index][target as usize] = Some(ans);
    ans
}
