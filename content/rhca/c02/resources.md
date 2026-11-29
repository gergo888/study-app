---
material: rhca
chapter: c02
searched: 2026-11-29
---

# Articles and videos

## English articles {#en-articles}

- [Managing file system permissions (RHEL 9, Configuring basic system settings)](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/managing-file-system-permissions_configuring-basic-system-settings)
  - source: Red Hat Documentation
  - score: 9
  - summary: Official RHEL guide to base permissions, the umask (default 0022 for users and root, as in the chapter), symbolic and octal chmod, and where the default umask is set for login and non-login shells.

- [Mastering grep with Regular Expressions for Efficient Text Search](https://www.digitalocean.com/community/tutorials/using-grep-regular-expressions-to-search-for-text-patterns-in-linux)
  - source: DigitalOcean Community
  - score: 8
  - published: 2013-07
  - summary: Long-standing, recently updated (2026) tutorial on grep options, anchors, bracket expressions, POSIX classes, quantifiers, grep -E and alternation, with runnable examples on a sample file.

- [Hard links and soft links in Linux explained](https://www.redhat.com/en/blog/linking-linux-explained)
  - source: Red Hat Blog (formerly Enable Sysadmin)
  - score: 8
  - published: 2020-09-21
  - summary: Short, accurate walkthrough of ln and ln -s with ls -li output: shared inodes, link counts, why hard links stay on one file system and how symlinks dangle.

- [Input Output & Error Redirection in Linux](https://linuxhandbook.com/redirection-linux/)
  - source: Linux Handbook
  - score: 8
  - published: 2025-01-06
  - summary: Practical guide to stdin/stdout/stderr, >, >>, <, 2>, 2>&1 and pipes, with many terminal examples; covers exactly the chapter's redirection section.

- [Linux directory tree: what each directory is for](https://www.stephane-robert.info/en/docs/linux/fundamentals/navigate-filesystem/filesystem-hierarchy/)
  - source: Stéphane Robert (free Linux course)
  - score: 8
  - summary: Current FHS lesson tested on AlmaLinux 10: every top-level directory, the /usr merge since RHEL 9, /tmp vs /var/tmp vs /run, with RHEL log and config locations and a quiz.

- [tar: create and extract a tar.gz archive](https://www.stephane-robert.info/en/docs/linux/references/tar/)
  - source: Stéphane Robert (free Linux course)
  - score: 8
  - summary: Thorough tar reference: c/x/t/f/v, -z/-j/-J (gzip, bzip2, xz), -C, automatic compression detection on extract, with measured gzip vs xz sizes and a troubleshooting table.

- [How to find out what a Linux command does](https://www.redhat.com/en/blog/linux-command-documentation)
  - source: Red Hat Blog (formerly Enable Sysadmin)
  - score: 7
  - published: 2022-04-26
  - summary: Quick tour of man pages (sections, / search, n/N), info pages and package docs — the RHCSA "use system documentation" objective. Note: the directory is /usr/share/doc (the article says docs).

## English videos {#en-videos}

- [Linux Crash Course - Understanding File & Directory Permissions](https://www.youtube.com/watch?v=4e669hSjaX8)
  - source: Learn Linux TV
  - score: 9
  - duration: 35:48
  - published: 2021-04-10
  - summary: Clear, well-paced explanation of the permission string, what r/w/x mean for files and directories, and changing permissions — from one of the most trusted Linux teaching channels.

- [Linux Crash Course - Symbolic Links](https://www.youtube.com/watch?v=zfSa-PEU3h4)
  - source: Learn Linux TV
  - score: 9
  - duration: 30:06
  - published: 2021-05-11
  - summary: Symlinks in depth, plus inodes and the difference between hard and soft links — the chapter's links section in video form.

- [How to Archive Folders in Linux (tar and gzip tutorial)](https://www.youtube.com/watch?v=2iwumBcfd58)
  - source: Learn Linux TV
  - score: 8
  - duration: 25:30
  - published: 2022-08-08
  - summary: Creating, listing and extracting tar archives and combining tar with gzip, step by step with demos.

- [Use the Man Command to Learn Any Linux Command](https://www.youtube.com/watch?v=wJzkCiHWNkQ)
  - source: Akamai Developers (presented by Learn Linux TV)
  - score: 8
  - duration: 16:06
  - published: 2023-06-14
  - summary: Navigating and searching man pages, man page sections and getting help for built-in commands — chaptered and to the point.

- [Using essential tools in Linux - Linux for beginners](https://www.youtube.com/watch?v=_wFTBd8eFGU)
  - source: Sander van Vugt, RhatCertification
  - score: 8
  - duration: 47:33
  - published: 2019-04-18
  - summary: Free lesson from a well-known RHCSA trainer: logging in, essential command-line tools, getting help with man, and a practice lab.

- [Shell Scripting Part 1 - RHCSA v9 Review](https://www.youtube.com/watch?v=K5P11y279LQ)
  - source: beanologi
  - score: 7
  - duration: 13:43
  - published: 2022-12-12
  - summary: RHCSA-on-RHEL-9 review of redirection and grep, the building blocks used in exam tasks.

- [The Secret Behind Linux File Permissions: umask Explained](https://www.youtube.com/watch?v=4FsF6Y3lkqc)
  - source: KeepItTechie
  - score: 7
  - duration: 11:54
  - published: 2025-10-01
  - summary: Focused explanation of how umask sets default permissions and how to change it; shown on Ubuntu, but the umask behaviour is the same on RHEL.

- [Linux in 3h - #6 Input/Output redirection, pipes, grep, wc, sort, tail](https://www.youtube.com/watch?v=YtxYq4R8dQE)
  - source: LinuxCloudHacks
  - score: 7
  - duration: 16:12
  - published: 2023-09-03
  - summary: Redirection, pipes and the text tools from the chapter (grep, wc, sort, tail) demonstrated in one session.

## Hungarian articles {#hu-articles}

- [104.5 Fájl jogosultságok és tulajdonjogok kezelése – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/104/104.5/104.5_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: Az LPI hivatalos, magyarra fordított tananyaga: tulajdonos, csoport, rwx jogok, szimbolikus és oktális chmod, chown, chgrp és umask részletesen, gyakorlatokkal.

- [103.4 Folyamok, csövek és átirányítások használata – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/103/103.4/103.4_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: Szabványos bemenet, kimenet és hibakimenet (0, 1, 2), a >, >>, <, 2> és 2>&1 átirányítások – pontosan a fejezet átirányítással foglalkozó része, példákkal.

- [104.6 Szimbolikus és hard linkek létrehozása és megváltoztatása – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/104/104.6/104.6_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: Hard és szimbolikus linkek, inode-ok, ln és ln -s, a linkek korlátai és a törött linkek – világos magyarázat gyakorlófeladatokkal.

- [103.7 Keresés szövegfájlokban reguláris kifejezések segítségével – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/103/103.7/103.7_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: Reguláris kifejezések alapjai: horgonyok, karakterosztályok (pl. [[:digit:]]), ismétlésjelzők, alap és kiterjesztett regex – a grep használatához.

- [103.3 Alapvető fájl-menedzsment – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/103/103.3/103.3_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: Fájlok és könyvtárak kezelése: ls, cp, mv, rm, mkdir, rmdir, touch és a helyettesítő karakterek (globbing) részletes példákkal.

- [103.3 Alapvető fájl-menedzsment – 2. lecke](https://learning.lpi.org/hu/learning-materials/101-500/103/103.3/103.3_02/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: Fájlok keresése a find paranccsal, archiválás tar-ral és tömörítés gzip/bzip2/xz-vel – a fejezet archiválással foglalkozó részéhez.

- [104.7 Rendszerfájlok keresése és a fájlok megfelelő helyre helyezése – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/104/104.7/104.7_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: A Filesystem Hierarchy Standard (FHS) magyarul: mire való a /etc, /var, /usr, /tmp és a többi könyvtár, valamint fájlok keresése a rendszerben.

- [103.1 Munka a parancssorban – 1. lecke](https://learning.lpi.org/hu/learning-materials/101-500/103/103.1/103.1_01/)
  - source: Linux Professional Institute – tananyag magyarul
  - score: 9
  - summary: A Bash parancssor alapjai, parancsok szerkezete, valamint a súgó használata: man oldalak, szekciók és az apropos (man -k).

- [20/80 – Unix és Linux alapismeretek rendszergazdáknak](https://mek.oszk.hu/12800/12806/12806.pdf)
  - source: E-közigazgatási Szabad Szoftver Kompetencia Központ (MEK)
  - score: 8
  - published: 2014-04-11
  - summary: Ingyenes (CC-BY-SA) magyar könyv rendszergazdáknak: parancssor, sudo, fájlkezelés, elérési utak, tömörítés, chmod/chown/chgrp/umask. Régebbi, de az alapok ma is érvényesek.

- [Linux terminál alapok (Egyszerűbb mint gondolnád)](https://pingvinbazis.hu/2024/10/31/linux-terminal-alapok-oktatoanyag/)
  - source: PingvinBázis
  - score: 7
  - published: 2024-10-31
  - summary: Közérthető bevezető a terminálhoz: navigálás, fájlkezelés, linkek, chmod/chown, pipe és átirányítás, man. Apró pontatlanság: az ls -l a módosítás idejét mutatja, nem a létrehozásét.

## Hungarian videos {#hu-videos}

- [Linux alapismeretek - Alapparancsok](https://www.youtube.com/watch?v=ZyQELacHYzU)
  - source: Tanár Úr szertára
  - score: 8
  - duration: 43:16
  - published: 2020-11-25
  - summary: Tanári magyarázat az alapparancsokról: navigáció (cd, ls), fájl- és könyvtárkezelés, helyettesítő karakterek, kimenet-átirányítás, pipe, keresés és számolás.

- [Linux terminál alapok, ami nélkül...](https://www.youtube.com/watch?v=dmJZ-pd2gcc)
  - source: Magyar Linux Videók
  - score: 7
  - duration: 1:13:26
  - published: 2021-05-03
  - summary: Részletes bevezető a terminálhoz: navigálás, fájlok és könyvtárak létrehozása, szerkesztése, alap rendszerinformációk – kezdőknek.

- [Debian Lépésről-lépésre (DLL) - 08 | A Linux fájlrendszer (alapok)](https://www.youtube.com/watch?v=TLwWVt0ODSc)
  - source: Sólyom Jöran
  - score: 7
  - duration: 54:56
  - published: 2022-09-10
  - summary: A Linux fájlrendszer és az FHS: a legfontosabb könyvtárak célja és tartalma, kísérő jegyzetekkel (okis.hu/debian). Debianon mutatja be, de a szerkezet RHEL-en is ugyanez.
