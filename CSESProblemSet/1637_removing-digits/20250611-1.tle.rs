use std::cmp::min;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_line(&mut buf)?;
    let n = buf.trim().parse::<i32>().unwrap();
    buf.clear();

    println!("{}", solve(n));

    Ok(())
}

fn solve(n: i32) -> i32 {
    if n == 0 {
        return 0;
    }
    let mut ds = n;
    let mut ans: Option<i32> = None;
    while ds > 0 {
        let d = ds % 10;
        if d != 0 && n - d >= 0 {
            let a2 = solve(n - d);
            if let Some(a) = ans {
                ans = Some(min(a, a2 + 1));
            } else {
                ans = Some(a2 + 1);
            }
        }
        ds /= 10;
    }
    ans.unwrap()
}

/*
27
27 20 18 10 9 0

f(27) = f(27-7) or f(27-2)
*/
