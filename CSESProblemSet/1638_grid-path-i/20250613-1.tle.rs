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
    if p0.0 >= n || p0.1 >= n {
        return 0;
    }
    if grid[p0.0][p0.1] == '*' {
        return 0;
    }
    if p0.0 == n - 1 && p0.1 == n - 1 {
        return 1;
    }

    solve(grid, (p0.0 + 1, p0.1)) + solve(grid, (p0.0, p0.1 + 1))
}

/*
4
....
.*..
...*
*...
*/
