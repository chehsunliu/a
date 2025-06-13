use std::cmp::{max, min};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    let (_, x) = buf.trim().split_once(' ').unwrap();
    let x = x.parse::<i32>().unwrap();
    buf.clear();

    std::io::stdin().read_line(&mut buf)?;
    let prices: Vec<i32> = buf
        .trim()
        .split_ascii_whitespace()
        .map(|s| s.parse::<i32>().unwrap())
        .collect();
    buf.clear();

    std::io::stdin().read_line(&mut buf)?;
    let pages: Vec<i32> = buf
        .trim()
        .split_ascii_whitespace()
        .map(|s| s.parse::<i32>().unwrap())
        .collect();
    buf.clear();

    println!("{}", solve(&prices, &pages, x));

    Ok(())
}

fn solve(prices: &Vec<i32>, pages: &Vec<i32>, x: i32) -> i32 {
    let n = pages.len();
    let mut dp: Vec<Vec<i32>> = vec![vec![0; x as usize + 1]; n];

    for j in 0..=x {
        dp[0][j as usize] = if j >= prices[0] { pages[0] } else { 0 };
    }
    for i in 1..n {
        for j in 0..=x {
            dp[i][j as usize] = if j >= prices[i] {
                max(
                    dp[i - 1][(j - prices[i]) as usize] + pages[i],
                    dp[i - 1][j as usize],
                )
            } else {
                dp[i - 1][j as usize]
            };
        }
    }

    dp[n - 1][x as usize]
}

/*
4
....
.*..
...*
*...
*/
