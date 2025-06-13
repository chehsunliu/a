use std::cmp::{max, min};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    buf.clear();

    let mut grid: Vec<Vec<char>> = Vec::new();
    while std::io::stdin().read_line(&mut buf)? != 0 {
        grid.push(buf.trim().chars().collect());
        buf.clear();
    }

    println!("{}", solve(&grid, (0, 0)));

    Ok(())
}

fn solve(grid: &Vec<Vec<char>>, p0: (usize, usize)) -> i32 {
    let n = grid.len();
    let mut dp: Vec<Vec<i32>> = vec![vec![0; n]; n];

    for i in 0..n {
        for j in 0..n {
            if i == 0 && j == 0 {
                dp[i][j] = (grid[i][j] == '.') as i32;
                continue;
            }
            if grid[i][j] == '*' {
                dp[i][j] = 0;
                continue;
            }

            let v1 = if i >= 1 { dp[i - 1][j] } else { 0 };
            let v2 = if j >= 1 { dp[i][j - 1] } else { 0 };
            dp[i][j] = (v1 + v2) % 1_000_000_007;
        }
    }

    dp[n - 1][n - 1]
}

/*
4
....
.*..
...*
*...
*/
