use std::collections::VecDeque;

type Region = Vec<Vec<char>>;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let regions = read_input_data()?;

    let ans = regions
        .iter()
        .map(|r| calculate(r))
        .reduce(|a, b| a * b)
        .unwrap();

    println!("{}", ans);

    Ok(())
}

fn read_input_data() -> std::io::Result<Vec<Region>> {
    let mut buf = String::new();
    let mut regions: Vec<Vec<Vec<char>>> = vec![vec![]];

    while std::io::stdin().read_line(&mut buf)? > 0 {
        if buf.trim().is_empty() {
            regions.push(vec![]);
            continue;
        }

        let mut region = regions.last_mut().unwrap();
        region.push(buf.trim().chars().collect());
        buf.clear();
    }

    Ok(regions)
}

const OFFSETS: [(i32, i32); 4] = [(0, -1), (0, 1), (-1, 0), (1, 0)];

fn calculate(region: &Region) -> u128 {
    let mut ds = vec![vec![i32::MAX; region[0].len()]; region.len()];
    let mut queue = VecDeque::new();

    for i in 0..region.len() {
        for j in 0..region[0].len() {
            if region[i][j] == '@' {
                ds[i][j] = 0;
                queue.push_back((i, j));
            }
        }
    }

    while let Some(pos) = queue.pop_front() {
        let d = ds[pos.0][pos.1];

        for offset in OFFSETS {
            let pos2 = (pos.0 as i32 + offset.0, pos.1 as i32 + offset.1);
            let pos2 = (pos2.0 as usize, pos2.1 as usize);

            if region[pos2.0][pos2.1] == '#' || ds[pos2.0][pos2.1] <= d + 1 {
                continue;
            }

            ds[pos2.0][pos2.1] = d + 1;
            queue.push_back(pos2);
        }
    }

    let mut result = 0;
    for i in 0..region.len() {
        for j in 0..region[0].len() {
            if region[i][j] == 'S' {
                result += ds[i][j];
            }
        }
    }

    result as u128
}
