use std::cmp::{max, min};
use std::collections::HashMap;
use std::io::Read;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();
    let mut lines: Vec<Vec<char>> = vec![];

    while std::io::stdin().read_line(&mut buf)? > 0 {
        lines.push(buf.trim().chars().collect());
        buf.clear();
    }

    println!("{}", solve(lines));

    Ok(())
}

fn solve(lines: Vec<Vec<char>>) -> u32 {
    let mut ans = 0;

    for line in lines {
        for length in 1..line.len() + 1 {
            let mut instructions: Vec<char> = Vec::from(&line[0..length]);
            let mut is_valid_instruction = true;

            for i in 0..line.len() {
                let instruction_idx = i % instructions.len();
                if line[i] == instructions[instruction_idx] {
                    continue;
                }

                if line[i] == '?' {
                    continue;
                }

                if instructions[instruction_idx] == '?' {
                    instructions[instruction_idx] = line[i];
                    continue;
                }

                is_valid_instruction = false;
                break;
            }

            if is_valid_instruction {
                println!(
                    "{}: {} ({})",
                    z(&line),
                    z(&instructions),
                    instructions.len()
                );
                ans += instructions.len() as u32;
                break;
            }
        }
    }

    ans
}

fn z(line: &[char]) -> String {
    line.iter().collect()
}
