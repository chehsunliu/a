use std::collections::{HashMap, HashSet};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let seed = read_seed()?;
    let p_start = read_password_start()?;
    let p_len = read_password_length()?;

    println!("{}", solve(seed, p_start, p_len));

    Ok(())
}

fn solve(mut seed: String, p_start: usize, p_len: usize) -> String {
    for i in 0..p_start {
        let s_tmp = seed[(i..(i + i + 1))].chars().rev().collect::<String>();
        seed.push_str(&s_tmp);
    }

    seed[p_start - 1..(p_start - 1 + p_len)].to_string()
}

fn read_seed() -> std::io::Result<String> {
    let mut buf = String::new();
    std::io::stdin().read_line(&mut buf)?;

    let (_, seed) = buf.trim().split_once(' ').unwrap();
    Ok(seed.to_string())
}

fn read_password_start() -> std::io::Result<usize> {
    let mut buf = String::new();
    std::io::stdin().read_line(&mut buf)?;

    let tokens: Vec<&str> = buf.trim().splitn(3, ' ').collect();
    Ok(tokens.last().unwrap().parse::<usize>().unwrap())
}

fn read_password_length() -> std::io::Result<usize> {
    let mut buf = String::new();
    std::io::stdin().read_line(&mut buf)?;

    let tokens: Vec<&str> = buf.trim().splitn(3, ' ').collect();
    Ok(tokens.last().unwrap().parse::<usize>().unwrap())
}
