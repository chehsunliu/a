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
    f(0, target, &coins)
}

fn f(index: usize, target: i32, coins: &Vec<i32>) -> i32 {
    if target == 0 {
        return 0;
    }
    if target < 0 || index >= coins.len() {
        return -1;
    }

    let v1 = f(index, target - coins[index], coins);
    let v2 = f(index + 1, target, coins);

    if v1 < 0 && v2 < 0 {
        return -1;
    }
    if v1 < 0 {
        return v2;
    }
    if v2 < 0 {
        return v1 + 1;
    }

    min(v1 + 1, v2)
}
