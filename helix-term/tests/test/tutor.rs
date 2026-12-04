// NOTE: (slugbyte) Each test types the keys of a runtime/tutor exercise that depends on a fork
// binding, so a keymap change that breaks the tutor fails here instead of confusing a reader.

use super::*;

const RUST_SNIPPET: &str = indoc! {r#"
    fn area(width: u32, height: u32) -> u32 {
        width * height
    }

    fn main() {
        let size = area(3, 4);
        println!("{}", size);
    }
"#};

#[tokio::test(flavor = "multi_thread")]
async fn tutor_14_1_l_selects_to_line_end() -> anyhow::Result<()> {
    // L extends from the cursor to the end of the line, d deletes it.
    test((
        "Keep this sentence. #[T|]#HE REST OF THIS LINE IS NOISE\n",
        "Ld",
        "Keep this sentence. #[\n|]#",
    ))
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_14_1_h_selects_to_first_non_blank() -> anyhow::Result<()> {
    // H extends from the cursor back to the first non-blank character, d deletes it.
    test((
        "    NOISE AT THE START OF THIS LINE:#[ |]#keep this part.\n",
        "Hd",
        "    #[k|]#eep this part.\n",
    ))
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_14_4_k_keeps_matching_selections() -> anyhow::Result<()> {
    // x selects the line, s splits on pets, K keeps the cats, c changes them without yanking,
    // and the second escape keeps only the primary selection.
    test((
        "#[o|]#ne cat, one dog, two cats, two dogs\n",
        "xscat|dog<ret>Kcat<ret>cbird<esc><esc>",
        "one bird#[,|]# one dog, two birds, two dogs\n",
    ))
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_16_2_alt_arrows_select_by_syntax() -> anyhow::Result<()> {
    // Alt-Up twice grows the cursor to the identifier, then the parameter. Alt-Right steps over
    // the comma sibling first, then onto the next parameter.
    test_with_config(
        AppBuilder::new().with_file("foo.rs", None),
        (
            RUST_SNIPPET.replacen("width:", "#[w|]#idth:", 1),
            "<A-up><A-up><A-right><A-right>",
            RUST_SNIPPET.replacen("height: u32", "#[height: u32|]#", 1),
        ),
    )
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_16_3_mia_changes_an_argument() -> anyhow::Result<()> {
    // mia selects the argument under the cursor and c replaces it.
    test_with_config(
        AppBuilder::new().with_file("foo.rs", None),
        (
            RUST_SNIPPET.replacen("area(3,", "area(#[3|]#,", 1),
            "miac5<esc>",
            RUST_SNIPPET.replacen("area(3,", "area(5#[,|]#", 1),
        ),
    )
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_17_1_c_does_not_clobber_the_yank() -> anyhow::Result<()> {
    // y yanks red, c changes blue without yanking, Alt-p still replaces yellow with red.
    test((
        "#[r|]#ed blue yellow\n",
        "eyfb;ecgreen<esc>fy;e<A-p>",
        "red green #[red|]#\n",
    ))
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_17_3_ctrl_w_deletes_words_back() -> anyhow::Result<()> {
    // Three Ctrl-w presses delete the three junk words, then the fix is typed in.
    test((
        "#[T|]#his line ends with some junk junk junk\n",
        "A<C-w><C-w><C-w>text.<esc>",
        "This line ends with some text.#[\n|]#",
    ))
    .await?;
    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn tutor_17_5_find_and_replace_in_a_paragraph() -> anyhow::Result<()> {
    // mip selects the paragraph, s selects every foo, c renames them, escape keeps the primary.
    test((
        indoc! {"\
            #[l|]#et foo = 0;
            foo = foo + 1;
            print(foo);
        "},
        "mipsfoo<ret>ccount<esc><esc>",
        indoc! {"\
            let count#[ |]#= 0;
            count = count + 1;
            print(count);
        "},
    ))
    .await?;
    Ok(())
}
