use super::*;

// Progression: A -> B -> C -> D
//              as we press `A-)`
const A: &str = indoc! {"
    #(a|)#
    #(b|)#
    #(c|)#
    #[d|]#
    #(e|)#"
};

const B: &str = indoc! {"
    #(e|)#
    #(a|)#
    #(b|)#
    #(c|)#
    #[d|]#"
};

const C: &str = indoc! {"
    #[d|]#
    #(e|)#
    #(a|)#
    #(b|)#
    #(c|)#"
};

const D: &str = indoc! {"
    #(c|)#
    #[d|]#
    #(e|)#
    #(a|)#
    #(b|)#"
};

#[tokio::test(flavor = "multi_thread")]
async fn rotate_selection_contents_forward_repeated() -> anyhow::Result<()> {
    test((A, "<space>?rotate_selection_contents_forward<ret>", B)).await?;
    test((B, "<space>?rotate_selection_contents_forward<ret>", C)).await?;
    test((C, "<space>?rotate_selection_contents_forward<ret>", D)).await?;

    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn rotate_selection_contents_forward_with_count() -> anyhow::Result<()> {
    test((A, "2<space>?rotate_selection_contents_forward<ret>", C)).await?;
    test((A, "3<space>?rotate_selection_contents_forward<ret>", D)).await?;
    test((B, "2<space>?rotate_selection_contents_forward<ret>", D)).await?;

    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn rotate_selection_contents_backward_repeated() -> anyhow::Result<()> {
    test((D, "<space>?rotate_selection_contents_backward<ret>", C)).await?;
    test((C, "<space>?rotate_selection_contents_backward<ret>", B)).await?;
    test((B, "<space>?rotate_selection_contents_backward<ret>", A)).await?;

    Ok(())
}

#[tokio::test(flavor = "multi_thread")]
async fn rotate_selection_contents_backward_with_count() -> anyhow::Result<()> {
    test((D, "2<space>?rotate_selection_contents_backward<ret>", B)).await?;
    test((D, "3<space>?rotate_selection_contents_backward<ret>", A)).await?;
    test((C, "2<space>?rotate_selection_contents_backward<ret>", A)).await?;

    Ok(())
}
