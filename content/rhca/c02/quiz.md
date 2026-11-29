---
material: rhca
chapter: c02
---

## access-unix-principles
- q-en: Which of these is one of the Unix design principles described in the chapter?
- q-hu: Az alábbiak közül melyik a fejezetben leírt Unix tervezési elvek egyike?
- [ ] Configuration is kept in a binary registry | A konfiguráció bináris adatbázisban (registry) van
- [ ] Tools should ask the user interactively for their input | Az eszközök interaktívan kérjék be az adatokat
- [x] Each program does one thing, but does it well | Minden program egy dolgot csinál, de azt jól
- [ ] One large tool should cover as many tasks as possible | Egy nagy eszköz fedjen le minél több feladatot
- why-en: Unix prefers small single-purpose tools combined with pipes, non-interactive options/arguments and flat text configuration files.
- why-hu: A Unix a kis, egycélú eszközöket részesíti előnyben, pipe-pal összefűzve, nem interaktív kapcsolókkal/argumentumokkal és egyszerű szöveges konfigurációs fájlokkal.

## access-ways
- q-en: You connect with ssh to a server for the first time. What does ssh do?
- q-hu: Először kapcsolódsz ssh-val egy szerverhez. Mit csinál az ssh?
- [ ] It refuses the connection until the key is copied manually | Elutasítja a kapcsolatot, amíg kézzel át nem másolod a kulcsot
- [x] Shows the server's key fingerprint and asks you to confirm | Megmutatja a szerver kulcsának ujjlenyomatát, és megerősítést kér
- [ ] Opens the web console on port 9090 | Megnyitja a webkonzolt a 9090-es porton
- [ ] Logs you in as root automatically | Automatikusan rootként léptet be
- why-en: On the first connection the host key is unknown, so ssh displays its fingerprint and asks whether to continue.
- why-hu: Első kapcsolódáskor a gép kulcsa ismeretlen, ezért az ssh kiírja az ujjlenyomatát, és megkérdezi, folytassa-e.

## access-web-console
- q-en: On which port is the RHEL web console (Cockpit) available by default?
- q-hu: Alapértelmezés szerint melyik porton érhető el a RHEL webkonzolja (Cockpit)?
- [ ] 443
- [ ] 8080
- [ ] 22
- [x] 9090
- why-en: The web console listens on https://server:9090/. Port 22 is SSH; 443 and 8080 are typical web server ports.
- why-hu: A webkonzol a https://szerver:9090/ címen érhető el. A 22 az SSH portja; a 443 és a 8080 tipikus webszerver-portok.

## bash-prompt
- q-en: The prompt ends with # instead of $. What does this tell you?
- q-hu: A prompt $ helyett #-re végződik. Mit jelent ez?
- [x] You are working as the root user | Root felhasználóként dolgozol
- [ ] The current directory is the root directory / | Az aktuális könyvtár a gyökérkönyvtár (/)
- [ ] The shell is zsh, not Bash | A shell zsh, nem Bash
- [ ] The previous command failed | Az előző parancs hibával futott le
- why-en: By convention $ is the prompt of regular users and # the prompt of the administrative user root.
- why-hu: Megállapodás szerint a $ a normál felhasználók, a # pedig az adminisztrátor root promptja.

## bash-su
- q-en: What does the dash in su - do?
- q-hu: Mit csinál a kötőjel a su - parancsban?
- [ ] Switches to the previous user | Visszavált az előző felhasználóra
- [ ] Runs a single command and returns | Egyetlen parancsot futtat, majd visszatér
- [x] Starts a login shell that reads the login configuration files | Login shellt indít, amely beolvassa a bejelentkezési konfigurációs fájlokat
- [ ] Asks for the current user's password instead of root's | A root helyett a saját jelszavadat kéri
- why-en: su - (no username → root) starts a login shell; without the dash you get a non-login shell. Running one command with your own password is what sudo does.
- why-hu: A su - (felhasználónév nélkül → root) login shellt indít; kötőjel nélkül nem login shellt kapsz. Egyetlen parancsot a saját jelszóval a sudo futtat.

## bash-sudo-id
- q-en: Which command shows the UID, GID, group memberships and SELinux context of the current user?
- q-hu: Melyik parancs mutatja meg az aktuális felhasználó UID-ját, GID-ját, csoporttagságait és SELinux-kontextusát?
- [ ] whoami
- [x] id
- [ ] who
- [ ] su -
- why-en: id prints uid, gid, groups and context. whoami prints only the effective username; who lists logged-in users.
- why-hu: Az id kiírja az uid-t, gid-t, a csoportokat és a kontextust. A whoami csak az effektív felhasználónevet, a who a bejelentkezett felhasználókat listázza.

## bash-shortcuts-history
- q-en: Which Bash shortcut inserts the last argument of the previous command?
- q-hu: Melyik Bash-gyorsbillentyű szúrja be az előző parancs utolsó argumentumát?
- [ ] Ctrl+r
- [ ] !!
- [ ] Tab
- [x] Alt+.
- why-en: Alt+. inserts the last argument. Ctrl+r searches the history, !! re-runs the whole last command, Tab autocompletes.
- why-hu: Az Alt+. az utolsó argumentumot szúrja be. A Ctrl+r az előzményekben keres, a !! a teljes utolsó parancsot futtatja újra, a Tab kiegészít.

## bash-shortcuts-signals
- q-en: You pressed Ctrl+z on a running command. How do you let it continue in the background?
- q-hu: Lenyomtad a Ctrl+z-t egy futó parancson. Hogyan folytatod a háttérben?
- [x] bg
- [ ] fg
- [ ] Ctrl+q
- [ ] Ctrl+c
- why-en: Ctrl+z pauses the job (SIGTSTP); bg resumes it in the background, fg in the foreground. Ctrl+q only resumes terminal output after Ctrl+s; Ctrl+c kills.
- why-hu: A Ctrl+z felfüggeszti a feladatot (SIGTSTP); a bg a háttérben, az fg az előtérben folytatja. A Ctrl+q csak a Ctrl+s-sel megállított kimenetet indítja újra; a Ctrl+c leállít.

## bash-syntax
- q-en: Which command line is equivalent to ls -l -a -h?
- q-hu: Melyik parancssor egyenértékű az ls -l -a -h paranccsal?
- [ ] ls --lah
- [ ] ls -l,a,h
- [x] ls -lah
- [ ] ls - l a h
- why-en: One-letter short options can be joined after a single dash. Two dashes introduce a single long (word) option.
- why-hu: Az egybetűs rövid kapcsolók egyetlen kötőjel után összevonhatók. A két kötőjel egyetlen hosszú (szavas) kapcsolót vezet be.

## bash-command-types
- q-en: cd is part of the shell itself, not a file on disk. What kind of command is it?
- q-hu: A cd magának a shellnek a része, nem a lemezen lévő fájl. Milyen fajta parancs?
- [ ] External command | Külső parancs
- [ ] Alias | Alias
- [ ] Shell script | Shell-szkript
- [x] Built-in (internal) command | Beépített (belső) parancs
- why-en: Built-ins are embedded in the shell; external commands are executable files; aliases are user-defined shortcuts.
- why-hu: A beépített parancsok a shell részei; a külső parancsok futtatható fájlok; az aliasok felhasználói rövidítések.

## help-syntax-conventions
- q-en: In the synopsis tar {A|c|d|r|t|u|x} ..., what does A|c|d|r|t|u|x mean?
- q-hu: A tar {A|c|d|r|t|u|x} ... szintaxisban mit jelent az A|c|d|r|t|u|x?
- [x] Mutually exclusive choices — use only one of them | Egymást kizáró lehetőségek – csak egyet használhatsz
- [ ] All of them must be given together | Mindegyiket együtt kell megadni
- [ ] Optional items that can be repeated | Ismételhető, opcionális elemek
- [ ] Variable data to be replaced by your values | Változó adat, amelyet a saját értékeiddel kell helyettesíteni
- why-en: The vertical bar separates mutually exclusive options; [ ] marks optional items, ... repetition, CAPS or < > variable data.
- why-hu: A függőleges vonal egymást kizáró lehetőségeket választ el; a [ ] opcionális elemet, a ... ismétlést, a NAGYBETŰ vagy < > változó adatot jelöl.

## help-man-headings
- q-en: Which man page heading contains ready-to-use usage recipes?
- q-hu: Melyik man-oldal fejezet tartalmaz kész használati recepteket?
- [ ] SYNOPSIS
- [ ] SEE ALSO
- [x] EXAMPLES
- [ ] FILES
- why-en: EXAMPLES has usable recipes. SYNOPSIS is the syntax, SEE ALSO points to related tools, FILES lists related files.
- why-hu: Az EXAMPLES kész recepteket tartalmaz. A SYNOPSIS a szintaxis, a SEE ALSO kapcsolódó eszközökre mutat, a FILES a kapcsolódó fájlokat sorolja fel.

## help-man-sections
- q-en: In which manual section is the description of the /etc/passwd file format?
- q-hu: A kézikönyv melyik szekciójában van az /etc/passwd fájlformátum leírása?
- [ ] 1
- [ ] 8
- [ ] 2
- [x] 5
- why-en: Section 5 covers file formats and conventions (man 5 passwd). 1 is user commands (the passwd command), 8 administration commands, 2 system calls.
- why-hu: Az 5-ös szekció a fájlformátumoké és konvencióké (man 5 passwd). Az 1-es a felhasználói parancsoké (a passwd parancs), a 8-as az adminisztrációs parancsoké, a 2-es a rendszerhívásoké.

## help-man-k
- q-en: On a freshly installed system man -k passwd returns nothing. What is the most likely fix?
- q-hu: Frissen telepített rendszeren a man -k passwd semmit sem ad vissza. Mi a legvalószínűbb megoldás?
- [ ] Install the info package | Telepítsd az info csomagot
- [x] Run mandb as root to build the man page index | Futtasd rootként a mandb-t a man-index felépítéséhez
- [ ] Use man 5 passwd instead | Használd helyette a man 5 passwd-t
- [ ] Reboot to load the man pages | Indítsd újra a gépet a man oldalak betöltéséhez
- why-en: man -k searches the index built by mandb, refreshed daily by cron (man-db-cron). On a fresh system the index may not exist yet.
- why-hu: A man -k a mandb által épített indexben keres, amelyet naponta a cron frissít (man-db-cron). Friss rendszeren az index még nem feltétlenül létezik.

## help-less
- q-en: You searched with /error in a man page. Which key jumps to the next match?
- q-hu: Egy man oldalon a /error kereséssel kerestél. Melyik billentyű ugrik a következő találatra?
- [ ] N
- [ ] h
- [x] n
- [ ] q
- why-en: n repeats the search forward, N backward; h opens help and q quits less.
- why-hu: Az n előre ismétli a keresést, az N visszafelé; a h súgót nyit, a q kilép a less-ből.

## help-other-sources
- q-en: Which statement about info is true?
- q-hu: Melyik állítás igaz az info-ra?
- [ ] It is the Red Hat documentation portal | Ez a Red Hat dokumentációs portálja
- [ ] Every command has an info page | Minden parancsnak van info oldala
- [ ] It replaces /usr/share/doc | A /usr/share/doc-ot helyettesíti
- [x] It is GNU's hypertext help system and is not installed by default | A GNU hipertext súgórendszere, és alapból nincs telepítve
- why-en: info comes from the GNU project, is richer than man, not every command has an info page, and the info package must be installed.
- why-hu: Az info a GNU projektből származik, gazdagabb a man-nél, nem minden parancsnak van info oldala, és az info csomagot telepíteni kell.

## fhs-usr
- q-en: In RHEL 10, what is /bin?
- q-hu: Mi a /bin a RHEL 10-ben?
- [ ] A separate partition with boot files | Külön partíció a rendszerindító fájlokkal
- [x] A symbolic link to usr/bin | Szimbolikus link a usr/bin-re
- [ ] A virtual file system managed by the kernel | A kernel által kezelt virtuális fájlrendszer
- [ ] An empty directory for third-party binaries | Üres könyvtár külső programoknak
- why-en: /bin, /sbin, /lib and /lib64 are symlinks into /usr. Boot files are in /boot, third-party software in /opt.
- why-hu: A /bin, /sbin, /lib és /lib64 a /usr-be mutató szimbolikus linkek. A rendszerindító fájlok a /boot-ban, a külső szoftverek az /opt-ban vannak.

## fhs-etc-home-root
- q-en: Where is system-specific configuration stored?
- q-hu: Hol tárolódik a rendszerspecifikus konfiguráció?
- [x] /etc
- [ ] /opt
- [ ] /usr
- [ ] /var
- why-en: /etc holds configuration. /opt is for third-party packages, /usr for installed programs and libraries, /var for dynamic data such as logs.
- why-hu: Az /etc tárolja a konfigurációt. Az /opt a külső csomagoké, a /usr a telepített programoké és könyvtáraké, a /var a dinamikus adatoké, pl. a naplóké.

## fhs-var-tmp-run
- q-en: Which directory is meant for temporary files that must survive a reboot?
- q-hu: Melyik könyvtár való az újraindítást túlélő ideiglenes fájloknak?
- [ ] /tmp
- [ ] /run
- [x] /var/tmp
- [ ] /mnt
- why-en: /var/tmp keeps long-lived temporary files. /tmp is flushed at every reboot and /run holds runtime data that is gone after a reboot.
- why-hu: A /var/tmp a hosszabb életű ideiglenes fájloké. A /tmp minden újraindításkor kiürül, a /run futásidejű adatai pedig újraindítás után eltűnnek.

## fhs-kernel-dirs
- q-en: Which directories are virtual file systems that show kernel structures in memory?
- q-hu: Melyik könyvtárak a kernel memóriabeli struktúráit mutató virtuális fájlrendszerek?
- [ ] /boot and /dev | /boot és /dev
- [ ] /var and /run | /var és /run
- [ ] /srv and /opt | /srv és /opt
- [x] /proc and /sys | /proc és /sys
- why-en: /proc and /sys are not stored on disk; they are a kind of kernel API. /dev holds device nodes, /boot the kernel and bootloader.
- why-hu: A /proc és a /sys nincs a lemezen tárolva; egyfajta kernel API. A /dev az eszközfájloké, a /boot a kernelé és a rendszerbetöltőé.

## fhs-media-opt
- q-en: Which directory is intended for third-party packages?
- q-hu: Melyik könyvtár szolgál a külső (third-party) csomagoknak?
- [ ] /srv
- [x] /opt
- [ ] /mnt
- [ ] /media
- why-en: /opt is for optional third-party software; /srv for server data, /mnt for temporary mounts, /media for removable devices.
- why-hu: Az /opt az opcionális külső szoftvereké; a /srv a szerveradatoké, a /mnt az ideiglenes csatolásoké, a /media a cserélhető eszközöké.

## fhs-basics
- q-en: You mount a USB drive on /data, which already contains files. What happens to those files?
- q-hu: Egy USB-meghajtót a /data könyvtárba csatolsz, amelyben már vannak fájlok. Mi történik velük?
- [ ] They are deleted | Törlődnek
- [ ] They are copied onto the USB drive | Átmásolódnak az USB-meghajtóra
- [x] They are hidden until the drive is unmounted | Rejtve maradnak, amíg le nem választod a meghajtót
- [ ] The mount fails because the directory is not empty | A csatolás meghiúsul, mert a könyvtár nem üres
- why-en: The mounted file system covers the directory; the local files reappear after unmounting. That's why you mount on empty directories.
- why-hu: A csatolt fájlrendszer eltakarja a könyvtárat; a helyi fájlok leválasztás után újra látszanak. Ezért csatolunk üres könyvtárba.

## fhs-paths
- q-en: Your CWD is /home/user. Which path points to /etc/rc.d?
- q-hu: A munkakönyvtárad a /home/user. Melyik útvonal mutat a /etc/rc.d-re?
- [ ] ./etc/rc.d
- [ ] ~/etc/rc.d
- [ ] ../etc/rc.d
- [x] ../../etc/rc.d
- why-en: /home/user is two levels below /, so ../../ goes up to / and then down to etc/rc.d. ~/etc and ./etc point inside the home directory.
- why-hu: A /home/user két szinttel a / alatt van, így a ../../ felmegy a /-be, majd le az etc/rc.d-be. A ~/etc és a ./etc a saját könyvtáron belülre mutat.

## files-pwd-cd
- q-en: Which command takes you back to the directory you were in before the last cd?
- q-hu: Melyik parancs visz vissza abba a könyvtárba, ahol a legutóbbi cd előtt voltál?
- [x] cd -
- [ ] cd ..
- [ ] cd ~
- [ ] cd .
- why-en: cd - returns to the previous working directory. cd .. goes to the parent, cd ~ home, cd . stays in place.
- why-hu: A cd - az előző munkakönyvtárba lép vissza. A cd .. a szülőbe, a cd ~ haza visz, a cd . helyben marad.

## files-ls-options
- q-en: Which command shows the permissions of the directory Desktop itself, not its contents?
- q-hu: Melyik parancs mutatja meg magának a Desktop könyvtárnak a jogosultságait, nem a tartalmáét?
- [ ] ls -la Desktop/
- [x] ls -ld Desktop/
- [ ] ls -lR Desktop/
- [ ] ls -li Desktop/
- why-en: -d lists the directory entry itself. Without it ls -l shows the directory's content; -a adds hidden files, -i inode numbers.
- why-hu: A -d magát a könyvtárbejegyzést listázza. Nélküle az ls -l a könyvtár tartalmát mutatja; a -a a rejtett fájlokat, a -i az inode-számokat adja hozzá.

## files-ls-long
- q-en: An ls -l line starts with the character c. What is the file?
- q-hu: Egy ls -l sor c karakterrel kezdődik. Mi a fájl?
- [ ] A compressed archive | Tömörített archívum
- [ ] A symbolic link | Szimbolikus link
- [x] A character device file, e.g. /dev/urandom | Karakteres eszközfájl, pl. /dev/urandom
- [ ] A block device file, e.g. /dev/vda | Blokkos eszközfájl, pl. /dev/vda
- why-en: c = character device, b = block device, l = symbolic link, d = directory, - = regular file.
- why-hu: c = karakteres eszköz, b = blokkos eszköz, l = szimbolikus link, d = könyvtár, - = normál fájl.

## files-globbing
- q-en: Which file names does the glob file?.txt match?
- q-hu: Melyik fájlnevekre illeszkedik a file?.txt minta?
- [ ] file.txt and fileA.txt | file.txt és fileA.txt
- [x] fileA.txt and file1.txt, but not fileDd.txt | fileA.txt és file1.txt, de a fileDd.txt nem
- [ ] Every name that starts with file and ends with .txt | Minden file-lal kezdődő és .txt-re végződő név
- [ ] Only the literal name file?.txt | Csak a szó szerinti file?.txt név
- why-en: ? matches exactly one character — never zero, never two. * would match any number, including none.
- why-hu: A ? pontosan egy karakterre illeszkedik – sosem nullára, sosem kettőre. A * bármennyire illeszkedne, a nullát is beleértve.

## files-brace-mkdir-touch
- q-en: The directory backup does not exist. Which command creates backup/daily?
- q-hu: A backup könyvtár nem létezik. Melyik parancs hozza létre a backup/daily-t?
- [ ] mkdir backup/daily
- [ ] touch backup/daily
- [ ] mkdir -r backup/daily
- [x] mkdir -p backup/daily
- why-en: mkdir -p also creates missing parent directories. Plain mkdir fails without the parent; touch creates files, not directories.
- why-hu: Az mkdir -p a hiányzó szülőkönyvtárakat is létrehozza. A sima mkdir szülő nélkül hibát ad; a touch fájlt hoz létre, nem könyvtárat.

## files-cp-mv
- q-en: Which command copies the directory daily/ with all its content into the current directory?
- q-hu: Melyik parancs másolja a daily/ könyvtárat teljes tartalmával az aktuális könyvtárba?
- [x] cp -r daily/ .
- [ ] cp daily/ .
- [ ] mv -r daily/ .
- [ ] cp -i daily/ .
- why-en: cp needs -r for directories (without it: "-r not specified; omitting directory"). mv has no need for -r and would move, not copy.
- why-hu: A cp-nek könyvtárhoz -r kell (nélküle: „-r not specified; omitting directory”). Az mv-nek nem kell -r, és áthelyezne, nem másolna.

## files-rm-rmdir
- q-en: backup/daily contains files. What does rmdir backup/daily do?
- q-hu: A backup/daily fájlokat tartalmaz. Mit csinál az rmdir backup/daily?
- [ ] Deletes the directory and its files | Törli a könyvtárat a fájljaival együtt
- [ ] Deletes only the files and keeps the directory | Csak a fájlokat törli, a könyvtárat megtartja
- [ ] Asks for confirmation for every file | Minden fájlnál megerősítést kér
- [x] Fails with "Directory not empty" | Hibával leáll: „Directory not empty”
- why-en: rmdir removes only empty directories. To delete a directory with its content use rm -r.
- why-hu: Az rmdir csak üres könyvtárat töröl. Tartalommal együtt az rm -r töröl.

## files-dd-du
- q-en: In dd if=/dev/urandom of=file1.txt bs=1M count=1, what does of= specify?
- q-hu: A dd if=/dev/urandom of=file1.txt bs=1M count=1 parancsban mit ad meg az of=?
- [ ] The block size | A blokkméretet
- [x] The output file | A kimeneti fájlt
- [ ] The number of blocks | A blokkok számát
- [ ] The input file | A bemeneti fájlt
- why-en: if = input file, of = output file, bs = block size, count = number of blocks.
- why-hu: if = bemeneti fájl, of = kimeneti fájl, bs = blokkméret, count = blokkok száma.

## files-inode
- q-en: Which information is NOT stored in a file's inode?
- q-hu: Melyik információ NINCS a fájl inode-jában?
- [ ] Permissions | Jogosultságok
- [ ] Owner and group | Tulajdonos és csoport
- [x] The file name | A fájlnév
- [ ] Where the data is on disk | Hol vannak az adatok a lemezen
- why-en: Names are directory entries pointing to the inode — that is why one inode can have several names (hard links).
- why-hu: A nevek az inode-ra mutató könyvtárbejegyzések – ezért lehet egy inode-nak több neve (hard linkek).

## files-hard-links
- q-en: file1.txt and file3.txt are hard links to the same data. You delete file1.txt. What happens?
- q-hu: A file1.txt és a file3.txt ugyanannak az adatnak a hard linkjei. Törlöd a file1.txt-t. Mi történik?
- [ ] file3.txt becomes a broken link | A file3.txt törött link lesz
- [ ] The data is deleted and file3.txt is empty | Az adat törlődik, a file3.txt üres lesz
- [x] The link count drops to 1; the data stays available through file3.txt | A linkszám 1-re csökken; az adat a file3.txt-n keresztül elérhető marad
- [ ] The command fails because the file has two links | A parancs hibát ad, mert a fájlnak két linkje van
- why-en: Both names are equal pointers to the same inode; the data is freed only when the link count reaches 0. Broken links are a symlink problem.
- why-hu: Mindkét név egyenrangú mutató ugyanarra az inode-ra; az adat csak akkor szabadul fel, ha a linkszám 0 lesz. A törött link a szimbolikus linkek problémája.

## files-symlinks
- q-en: Which kind of link can point to a directory on another file system?
- q-hu: Melyik fajta link mutathat egy másik fájlrendszeren lévő könyvtárra?
- [x] A symbolic link created with ln -s | Az ln -s-sel létrehozott szimbolikus link
- [ ] A hard link created with ln | Az ln-nel létrehozott hard link
- [ ] Both | Mindkettő
- [ ] Neither | Egyik sem
- why-en: Hard links work only for files and only within one file system; symbolic links have neither limit.
- why-hu: A hard link csak fájlokra és csak egy fájlrendszeren belül működik; a szimbolikus linkre egyik korlát sem vonatkozik.

## perms-ownership
- q-en: Which files does ls use to turn the UID and GID stored in a file's metadata into names?
- q-hu: Melyik fájlok alapján fordítja az ls nevekre a fájl metaadataiban tárolt UID-t és GID-t?
- [ ] /etc/shadow and /etc/gshadow | /etc/shadow és /etc/gshadow
- [x] /etc/passwd and /etc/group | /etc/passwd és /etc/group
- [ ] /etc/login.defs and /etc/sudoers | /etc/login.defs és /etc/sudoers
- [ ] /etc/hosts and /etc/services | /etc/hosts és /etc/services
- why-en: /etc/passwd maps UIDs to user names and /etc/group maps GIDs to group names; if an entry is missing, ls shows the number.
- why-hu: Az /etc/passwd a UID-kat, az /etc/group a GID-kat fordítja nevekre; ha hiányzik a bejegyzés, az ls a számot mutatja.

## perms-check-order
- q-en: A file is owned by alice with mode r--rw-rw-. alice is also in the file's group. Can alice write to it?
- q-hu: Egy fájl tulajdonosa alice, módja r--rw-rw-. alice a fájl csoportjának is tagja. Írhat bele alice?
- [ ] Yes, through the group permissions | Igen, a csoportjogokon keresztül
- [ ] Yes, through the others permissions | Igen, a többiek jogain keresztül
- [ ] Yes, the owner can always write | Igen, a tulajdonos mindig írhat
- [x] No — the owner's r-- applies, and only the first match counts | Nem – a tulajdonos r-- joga érvényes, és csak az első egyezés számít
- why-en: Linux stops at the first match: alice's UID matches the owner, so only the user set (r--) is used; group and others are not checked.
- why-hu: A Linux az első egyezésnél megáll: alice UID-ja egyezik a tulajdonoséval, így csak a user halmaz (r--) érvényes; a csoportot és a többieket nem vizsgálja.

## perms-rwx
- q-en: Which permission on a directory lets you cd into it and access its entries?
- q-hu: Melyik könyvtárjog teszi lehetővé, hogy cd-vel belépj, és elérd a bejegyzéseit?
- [ ] r
- [ ] w
- [x] x
- [ ] t
- why-en: x on a directory allows access to entries (cd, long listing); r only lists names, w changes the content.
- why-hu: A könyvtáron az x engedi a bejegyzések elérését (cd, hosszú listázás); az r csak a nevek listázását, a w a tartalom módosítását.

## perms-chmod-symbolic
- q-en: A file has rw-r--r--. What does it have after chmod uo+x file?
- q-hu: Egy fájl joga rw-r--r--. Mi lesz a chmod uo+x file után?
- [x] rwxr--r-x
- [ ] rwxr-xr-x
- [ ] rw-r--r-x
- [ ] rwxr--r--
- why-en: uo+x adds x for the user (owner) and others only; the group stays r--.
- why-hu: Az uo+x csak a felhasználónak (tulajdonosnak) és a többieknek ad x jogot; a csoport r-- marad.

## perms-chmod-octal
- q-en: Which permissions does chmod 654 file set?
- q-hu: Milyen jogokat állít be a chmod 654 file?
- [ ] rw-r--r-x
- [ ] rwxr-xr--
- [ ] r-xrw-r--
- [x] rw-r-xr--
- why-en: 6 = 4+2 = rw-, 5 = 4+1 = r-x, 4 = r--.
- why-hu: 6 = 4+2 = rw-, 5 = 4+1 = r-x, 4 = r--.

## perms-umask
- q-en: The umask is 0022. What permissions does a newly created file get?
- q-hu: Az umask 0022. Milyen jogot kap egy újonnan létrehozott fájl?
- [ ] 755 (rwxr-xr-x)
- [x] 644 (rw-r--r--)
- [ ] 666 (rw-rw-rw-)
- [ ] 022 (----w--w-)
- why-en: Files start from 666 and the umask is removed: 666 − 022 = 644. 755 is what a new directory gets (from 777).
- why-hu: A fájlok 666-ból indulnak, ebből vonódik le az umask: 666 − 022 = 644. A 755-öt egy új könyvtár kapja (777-ből).

## perms-chown-chgrp
- q-en: As a regular user who owns file, which command can succeed without sudo?
- q-hu: Normál felhasználóként, a file tulajdonosaként melyik parancs sikerülhet sudo nélkül?
- [ ] chown ftp file
- [ ] chown ftp:ftp file
- [x] chgrp wheel file (if you are a member of wheel) | chgrp wheel file (ha tagja vagy a wheel csoportnak)
- [ ] chgrp root file (if you are not a member of root) | chgrp root file (ha nem vagy tagja a root csoportnak)
- why-en: Changing the owner requires root. The owner may change the group, but only to a group they belong to.
- why-hu: A tulajdonos megváltoztatásához root jog kell. A tulajdonos módosíthatja a csoportot, de csak olyanra, amelynek tagja.

## text-std-streams
- q-en: Which file descriptor number belongs to STDERR?
- q-hu: Melyik fájlleíró-szám tartozik a STDERR-hez?
- [ ] 0
- [ ] 1
- [x] 2
- [ ] 3
- why-en: STDIN = 0, STDOUT = 1, STDERR = 2 — that is why 2> redirects errors.
- why-hu: STDIN = 0, STDOUT = 1, STDERR = 2 – ezért irányítja át a 2> a hibákat.

## text-redirect-out
- q-en: You want to add a command's output to the end of log.txt without deleting its content. Which operator?
- q-hu: Egy parancs kimenetét a log.txt végére akarod fűzni, a tartalma törlése nélkül. Melyik operátor kell?
- [ ] >
- [x] >>
- [ ] 2>
- [ ] <
- why-en: >> appends STDOUT; > overwrites the file, 2> redirects STDERR, < feeds a file into STDIN.
- why-hu: A >> hozzáfűzi a STDOUT-ot; a > felülírja a fájlt, a 2> a STDERR-t irányítja át, a < fájlt ad a STDIN-re.

## text-redirect-both-in
- q-en: Which operator sends both STDOUT and STDERR to the same file, overwriting it?
- q-hu: Melyik operátor irányítja a STDOUT-ot és a STDERR-t is ugyanabba a fájlba, felülírva azt?
- [x] &>
- [ ] 2>
- [ ] >>
- [ ] &>>
- why-en: &> redirects both streams and overwrites; &>> appends both; 2> handles only STDERR, >> only STDOUT.
- why-hu: Az &> mindkét adatfolyamot átirányítja, felülírással; az &>> hozzáfűzi mindkettőt; a 2> csak a STDERR-t, a >> csak a STDOUT-ot kezeli.

## text-pipes-tee
- q-en: Which command saves the full output of cat /etc/passwd to all.txt and still passes it on to grep server?
- q-hu: Melyik parancs menti a cat /etc/passwd teljes kimenetét az all.txt-be, és közben továbbadja a grep server-nek?
- [ ] cat /etc/passwd > all.txt \| grep server
- [ ] cat /etc/passwd \| grep server > all.txt
- [ ] cat /etc/passwd \| grep server \| tee all.txt
- [x] cat /etc/passwd \| tee all.txt \| grep server
- why-en: tee writes its input to a file and to STDOUT at once. With > the output goes only to the file; tee after grep would save only the matching lines.
- why-hu: A tee egyszerre írja a bemenetét fájlba és a STDOUT-ra. A > esetén a kimenet csak a fájlba kerül; a grep utáni tee csak a találatokat mentené.

## text-head-tail
- q-en: How many lines does tail print when you don't give -n?
- q-hu: Hány sort ír ki a tail, ha nem adsz meg -n-t?
- [ ] 5
- [x] 10
- [ ] 20
- [ ] One screen | Egy képernyőnyit
- why-en: head and tail both default to 10 lines; -n N changes it.
- why-hu: A head és a tail is alapból 10 sort ír ki; a -n N módosítja.

## text-cut-wc
- q-en: Which command prints fields 1 and 3 of /etc/passwd, whose fields are separated by colons?
- q-hu: Melyik parancs írja ki az /etc/passwd 1. és 3. mezőjét (a mezőket kettőspont választja el)?
- [ ] cut -f: -d1,3 /etc/passwd
- [ ] wc -d: -f1,3 /etc/passwd
- [x] cut -d: -f1,3 /etc/passwd
- [ ] cut -c1,3 /etc/passwd
- why-en: -d sets the delimiter and -f the fields; -c would select characters, and wc only counts lines, words and bytes.
- why-hu: A -d az elválasztót, az -f a mezőket adja meg; a -c karaktereket választana ki, a wc pedig csak sorokat, szavakat és bájtokat számol.

## text-sort-uniq
- q-en: Why is uniq usually combined with sort (sort file | uniq)?
- q-hu: Miért kombináljuk a uniq-ot általában a sorttal (sort file | uniq)?
- [x] uniq only removes duplicates that are on adjacent lines | A uniq csak az egymás melletti ismétlődéseket szűri
- [ ] uniq cannot read files, only STDIN | A uniq nem tud fájlt olvasni, csak STDIN-t
- [ ] sort removes the empty lines uniq cannot handle | A sort eltávolítja az üres sorokat, amelyeket a uniq nem kezel
- [ ] uniq requires alphabetical input to start | A uniq csak ábécérendes bemenettel indul el
- why-en: uniq compares each line with the previous one only, so duplicates must be next to each other — sort arranges that.
- why-hu: A uniq minden sort csak az előzővel hasonlít össze, ezért az ismétlődéseknek egymás mellett kell lenniük – ezt a sort biztosítja.

## text-diff-patch
- q-en: How do you apply patchfile (made with diff -u) to original.txt?
- q-hu: Hogyan alkalmazod a (diff -u-val készült) patchfile-t az original.txt-re?
- [ ] diff original.txt < patchfile
- [ ] patch patchfile > original.txt
- [ ] cat patchfile >> original.txt
- [x] patch original.txt < patchfile
- why-en: patch reads the patch from STDIN and modifies original.txt. Appending the patch text would just add the diff lines to the file.
- why-hu: A patch a STDIN-ről olvassa a javítást, és módosítja az original.txt-t. A patch szövegének hozzáfűzése csak a diff sorait tenné a fájl végére.

## regex-grep
- q-en: Which grep option prints the lines that do NOT match the pattern?
- q-hu: Melyik grep kapcsoló írja ki a mintára NEM illeszkedő sorokat?
- [ ] -i
- [x] -v
- [ ] -r
- [ ] -n
- why-en: -v inverts the match. -i ignores case, -r searches recursively, -n would add line numbers.
- why-hu: A -v megfordítja az illeszkedést. A -i nem különbözteti meg a kis- és nagybetűt, a -r rekurzívan keres, a -n sorszámot írna ki.

## regex-anchors
- q-en: Which lines does grep ^[^a-z]y match?
- q-hu: Mely sorokra illeszkedik a grep ^[^a-z]y?
- [ ] Lines that start with y | Az y-nal kezdődő sorok
- [ ] Lines that contain no lowercase letters | A kisbetűt nem tartalmazó sorok
- [x] Lines whose first character is not a lowercase letter and second character is y | Amelyek első karaktere nem kisbetű, a második pedig y
- [ ] Lines that end with y | Az y-ra végződő sorok
- why-en: The first ^ anchors the line start; the ^ inside the brackets negates the set a–z; then a literal y follows.
- why-hu: Az első ^ a sor elejéhez horgonyoz; a szögletes zárójelen belüli ^ tagadja az a–z halmazt; utána egy y betű következik.

## regex-classes
- q-en: Which pattern matches lines that end with a digit?
- q-hu: Melyik minta illeszkedik a számjegyre végződő sorokra?
- [ ] ^[[:digit:]]
- [ ] [:digit:]$
- [ ] $[[:digit:]]
- [x] [[:digit:]]$
- why-en: A character class goes inside a bracket expression as [[:digit:]], and $ anchors the end of the line. ^ would anchor the start.
- why-hu: A karakterosztályt szögletes zárójelen belül, [[:digit:]] alakban írjuk, a $ pedig a sor végéhez horgonyoz. A ^ a sor elejéhez horgonyozna.

## regex-multipliers
- q-en: Which regex multiplier means "one or more of the previous character"?
- q-hu: Melyik ismétlésjelző jelenti azt, hogy „egy vagy több az előző karakterből”?
- [ ] *
- [ ] ?
- [x] +
- [ ] \{1\}
- why-en: + is one or more, * zero or more, ? zero or one, \{1\} exactly one. In basic grep write \+ or use grep -E.
- why-hu: A + egy vagy több, a * nulla vagy több, a ? nulla vagy egy, a \{1\} pontosan egy. Alap grepben \+ kell, vagy grep -E.

## regex-alternation
- q-en: What does \b match in a regular expression?
- q-hu: Mire illeszkedik a \b egy reguláris kifejezésben?
- [ ] A backspace character | Egy backspace karakterre
- [ ] Any blank character | Bármely szóközjellegű karakterre
- [x] A word boundary | Szóhatárra
- [ ] The beginning of the line | A sor elejére
- why-en: \b is the position between a word character and a non-word character; \B is any position that is not a word boundary. The line start is ^.
- why-hu: A \b a szókarakter és a nem szókarakter közötti pozíció; a \B minden olyan pozíció, amely nem szóhatár. A sor eleje a ^.

## archive-vs-compression
- q-en: What does archiving (without compression) do?
- q-hu: Mit csinál az archiválás (tömörítés nélkül)?
- [x] Collects files and their metadata into one file without reducing size | Egyetlen fájlba gyűjti a fájlokat a metaadataikkal, méretcsökkentés nélkül
- [ ] Reduces file size with an algorithm such as gzip | Algoritmussal (pl. gzip) csökkenti a méretet
- [ ] Moves old files to a backup directory | A régi fájlokat egy mentési könyvtárba helyezi
- [ ] Deletes duplicate files | Törli az ismétlődő fájlokat
- why-en: In Linux, archiving and compression are separate concepts: tar archives, gzip/bzip2/xz compress.
- why-hu: Linuxon az archiválás és a tömörítés külön fogalom: a tar archivál, a gzip/bzip2/xz tömörít.

## archive-tar-basics
- q-en: Which command lists the contents of test.tar without extracting it?
- q-hu: Melyik parancs listázza a test.tar tartalmát kibontás nélkül?
- [ ] tar -xvf test.tar
- [x] tar -tvf test.tar
- [ ] tar -cvf test.tar
- [ ] tar -lvf test.tar
- why-en: t lists, x extracts, c creates (and would overwrite the archive!).
- why-hu: A t listáz, az x kibont, a c létrehoz (és felülírná az archívumot!).

## archive-tar-compression
- q-en: Which command creates an xz-compressed archive?
- q-hu: Melyik parancs hoz létre xz-vel tömörített archívumot?
- [ ] tar -czf test.tar.xz test1/
- [ ] tar -cjf test.tar.xz test1/
- [x] tar -cJf test.tar.xz test1/
- [ ] tar -cxf test.tar.xz test1/
- why-en: Capital J is xz; z is gzip and j (lowercase) bzip2. x means extract and cannot be combined with c.
- why-hu: A nagy J az xz; a z a gzip, a kis j a bzip2. Az x kibontást jelent, és nem kombinálható a c-vel.

## archive-uncompress
- q-en: What happens to test.tar.bz2 after a successful bunzip2 test.tar.bz2?
- q-hu: Mi lesz a test.tar.bz2-vel egy sikeres bunzip2 test.tar.bz2 után?
- [ ] It is kept next to the new test.tar | Megmarad az új test.tar mellett
- [ ] It is extracted into a directory | Kibontódik egy könyvtárba
- [ ] It is converted to test.tar.gz | test.tar.gz-vé alakul
- [x] It is replaced by test.tar (the .bz2 file is deleted) | A helyére test.tar kerül (a .bz2 fájl törlődik)
- why-en: gunzip, bunzip2 and unxz delete the compressed file after uncompressing. They don't extract the tar archive — that is tar xvf.
- why-hu: A gunzip, a bunzip2 és az unxz kicsomagolás után törli a tömörített fájlt. A tar-archívumot nem bontják ki – az a tar xvf dolga.

## archive-for-loop
- q-en: In for i in {1..5}; do ...; done, where is the loop body?
- q-hu: A for i in {1..5}; do ...; done ciklusban hol van a ciklus törzse?
- [x] Between do and done | A do és a done között
- [ ] Between for and in | A for és az in között
- [ ] Inside the curly braces | A kapcsos zárójelekben
- [ ] After done | A done után
- why-en: The commands between do and done run once per value; {1..5} only generates the values 1–5 for $i.
- why-hu: A do és a done közötti parancsok értékenként egyszer futnak le; a {1..5} csak az 1–5 értékeket állítja elő az $i számára.
