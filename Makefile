ifndef user
$(error $$user environment variable is not set)
endif

DATE := $(shell date +%Y%m%d-%H%M%S)
INSTALL_DIR_SYSTEM := /usr/bin
INSTALL_PATH_SYSTEM := ${INSTALL_DIR_SYSTEM}/e

INSTALL_DIR_USER := ${user}/share/slugbyte/build/editor
INSTALL_PATH_USER := ${INSTALL_DIR_USER}/${DATE}-e
LINK_PATH_USER := ${user}/bin/e

build:
	mkdir -p ${INSTALL_DIR_USER}
	cargo build
	cp target/debug/e ${INSTALL_PATH_USER}-debug
	ln -sf ${INSTALL_PATH_USER}-debug ${user}/bin/e-debug

release:
	cargo build --release
	
# install a dated release build into $user/share/slugbyte/build/editor
# make a link to the new release in $user/bin
# make a backup of the previous release link called e-last
install-user: release
	mkdir -p ${INSTALL_DIR_USER}
	cp target/release/e ${INSTALL_PATH_USER}
	[ -L ${LINK_PATH_USER} ] && mv --force ${LINK_PATH_USER} ${LINK_PATH_USER}-last || true
	ln -sf ${INSTALL_PATH_USER} ${LINK_PATH_USER}

# install a release build into /usr/bin
install-sys: release
	sudo cp -f target/release/e ${INSTALL_PATH_SYSTEM}
	sudo chmod a+x ${INSTALL_PATH_SYSTEM}

install: install-user install-sys

# fetch + build tree-sitter grammars into ./runtime/grammars
# (cargo run sets CARGO_MANIFEST_DIR, so the repo runtime is used)
grammar:
	cargo run --release -- --grammar fetch
	cargo run --release -- --grammar build

# point ~/.config/helix/runtime at this repo's runtime so an installed e finds grammars/queries/themes
runtime-link:
	mkdir -p ${HOME}/.config/helix
	ln -sfn ${CURDIR}/runtime ${HOME}/.config/helix/runtime
