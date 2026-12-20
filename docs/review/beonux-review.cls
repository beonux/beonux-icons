% SPDX-FileCopyrightText: 2026 Sebastien Rousseau
% SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
%
% beonux-review: the beonux Icons Review, laid out as the beonux Build
% Workbook 0.0.2: A4 landscape, Inter, an eyebrow with a teal pill, a bold
% title and a lede, Porcelain and Dusk panels side by side, and a running
% footer. LuaLaTeX only (fontspec). Built by `make review`
% (docs/review/README.md); every value here is a Design System token or a
% measurement of the workbook's pages.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{beonux-review}[2026/12/20 beonux Icons Review]
\LoadClass[10pt]{article}

\RequirePackage{iftex}
\RequireLuaTeX
% Reproducible output: no build path or banner in the PDF. The dates come
% from SOURCE_DATE_EPOCH (make review sets it with FORCE_SOURCE_DATE=1) and
% the document ID from the version (review-data.tex).
\pdfvariable suppressoptionalinfo \numexpr 1+2+4+8\relax
\RequirePackage[a4paper,landscape,left=18.3mm,right=18.3mm,top=16mm,bottom=14mm,
  footskip=7.8mm,headheight=0pt,headsep=0pt]{geometry}
\RequirePackage{fontspec}
\RequirePackage{xcolor}
\RequirePackage{graphicx}
\RequirePackage{tikz}
\RequirePackage[most]{tcolorbox}
\RequirePackage{array}
\RequirePackage{colortbl}
\RequirePackage{booktabs}
\RequirePackage{tabularx}
\RequirePackage[hidelinks,pdfcreator={beonux-icons make review},pdfproducer={LuaLaTeX}]{hyperref}

% ---------------------------------------------------------------- fonts
% Inter and JetBrains Mono as TeX Live ships them, by file name, so the
% build never depends on what the system happens to have installed.
\setmainfont{Inter}[Extension=.otf, UprightFont=*-Regular, BoldFont=*-Bold,
  ItalicFont=*-Italic, BoldItalicFont=*-BoldItalic, Ligatures=TeX]
\newfontfamily\semibold{Inter}[Extension=.otf, UprightFont=*-SemiBold]
\newfontfamily\tracked{Inter}[Extension=.otf, UprightFont=*-SemiBold, LetterSpace=7]
\setmonofont{JetBrainsMono}[Extension=.otf, UprightFont=*-Regular, Scale=0.92]

% ---------------------------------------------------------------- colours
% Design System tokens (Design Guidelines 0.0.4) and the workbook's own.
\definecolor{beonux-black}{HTML}{14131A}   % ink
\definecolor{beonux-white}{HTML}{FFFFFF}
\definecolor{porcelain}{HTML}{F6F2EA}      % Porcelain surface
\definecolor{porcelain-ink}{HTML}{2A2320}  % Porcelain text-primary
\definecolor{dusk}{HTML}{16172A}           % Dusk surface-card
\definecolor{dusk-ink}{HTML}{F1F0F8}       % Dusk text-primary
\definecolor{teal}{HTML}{0E7F8C}           % the workbook's pill
\definecolor{lede}{HTML}{5F5852}           % lede and secondary text
\definecolor{eyebrow}{HTML}{8C837C}        % eyebrow
\definecolor{hair}{HTML}{DEDCDD}           % ink at 13% on white
\definecolor{code-ground}{HTML}{EFEEEF}    % ink at 7% on white
\definecolor{keep}{HTML}{1E7442}           % Porcelain status-ok
\definecolor{replace}{HTML}{B8261C}        % Porcelain status-critical
\definecolor{cover-lede}{HTML}{E8E6F2}
\definecolor{cover-ground}{HTML}{1B1C33}
\colorlet{panel-ink}{porcelain-ink}
\colorlet{panel-muted}{porcelain-ink!70!porcelain}

\color{beonux-black}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\linespread{1}
\frenchspacing
\hyphenpenalty=10000 \exhyphenpenalty=10000 % the workbook never hyphenates
\pagestyle{empty}
\renewcommand{\arraystretch}{1}

% ---------------------------------------------------------------- metadata
\newcommand\reviewtitle{beonux Icons Review}
\newcommand\@reviewversion{0.0.0}
\newcommand\@reviewdate{}
\newcommand\reviewversion[1]{\renewcommand\@reviewversion{#1}%
  \hypersetup{pdftitle={\reviewtitle\space#1}, pdfauthor={Sebastien Rousseau}}}
\newcommand\reviewdate[1]{\renewcommand\@reviewdate{#1}}
\newcommand\theversion{\@reviewversion}
% The page count the generator expects: a panel too tall for its page moves
% to the next one and leaves a page with only its head, so stop the build.
% After the last \clearpage the counter holds the page count (the cover is 0).
\newcommand\reviewpages[1]{\AtEndDocument{\clearpage
  \ifnum\value{page}=#1\relax\else
    \ClassError{beonux-review}{\the\value{page}\space pages, expected #1:
      a panel overflowed its page}{Make the cells smaller or put fewer on a page.}\fi}}

% One CSS pixel (1/96 in): the sizes the marks ship at.
\newlength\px
\setlength\px{0.26458mm}

% ---------------------------------------------------------------- footer
\def\ps@review{%
  \def\@oddhead{}\let\@evenhead\@oddhead
  \def\@oddfoot{\fontsize{6.5}{8}\selectfont\color{beonux-black}%
    \reviewtitle\space\textperiodcentered\space\@reviewversion\hfill\thepage}%
  \let\@evenfoot\@oddfoot}

% ---------------------------------------------------------------- eyebrow and pill
\newcommand\pill[1]{%
  \tikz[baseline=(p.base)]\node[fill=teal, text=white, rounded corners=1.5mm,
    inner xsep=2.2mm, inner ysep=0.7mm, minimum height=3.05mm]
    (p) {\fontsize{6}{6}\tracked\MakeUppercase{#1}};}
\newcommand\eyebrow[3]{%
  {\fontsize{7}{8}\tracked\color{eyebrow}\MakeUppercase{#1}\hspace{0.8mm}|\hspace{0.8mm}\MakeUppercase{#2}}%
  \hspace{2.4mm}\pill{#3}}

% ---------------------------------------------------------------- pages
\newcommand\@lastsection{}
\newcommand\reviewpage[5]{% section, sub, pill, title, lede
  \clearpage\pagestyle{review}\thispagestyle{review}%
  \def\@thissection{#1}%
  \ifx\@thissection\@lastsection\else
    \addcontentsline{toc}{revsection}{#1}\gdef\@lastsection{#1}\fi
  \addcontentsline{toc}{revpage}{#4}%
  \vspace*{-5.7mm}% the eyebrow's baseline 18 mm from the top, as in the workbook
  \eyebrow{#1}{#2}{#3}\par
  \vspace{2.2mm}%
  {\fontsize{16.5}{18}\bfseries\addfontfeatures{LetterSpace=-2}#4\par}%
  \vspace{2.6mm}%
  \parbox{135mm}{\raggedright\fontsize{9.2}{13.2}\selectfont\color{lede}#5}\par
  \vspace{4.2mm}}

% ---------------------------------------------------------------- contents
\newcommand\revleaders{\leaders\hbox to 1.1pt{\hss\raisebox{0.2ex}{\color{beonux-black!45}\rule{0.35pt}{0.35pt}}\hss}\hfill}
\newcommand\l@revsection[2]{%
  \par\addvspace{2.6mm}%
  \hbox to 84mm{\fontsize{8}{11}\bfseries #1\space\revleaders\space\makebox[5mm][r]{#2}}\par}
\newcommand\l@revpage[2]{%
  \hbox to 84mm{\hspace{3.4mm}\fontsize{7.3}{11}\selectfont\color{lede}#1\space
    \revleaders\space\makebox[5mm][r]{\color{beonux-black}#2}}\par}
\newcommand\reviewcontents{%
  \clearpage\pagestyle{review}\thispagestyle{review}%
  \vspace*{-4.35mm}%
  {\fontsize{26.5}{28}\bfseries\addfontfeatures{LetterSpace=-2}Contents\par}%
  \vspace{1.2mm}%
  \@starttoc{toc}}

% ---------------------------------------------------------------- panels
\newlength\cellw
\newlength\rowgap
\setlength\rowgap{3mm}
\newcommand\panelgap{4mm}
\newtcolorbox{revpanel}[3]{% colour, ink, title
  enhanced, nobeforeafter, box align=top, colback=#1, colframe=#1, boxrule=0pt,
  arc=2.5mm, left=4mm, right=4mm, top=3mm, bottom=4mm,
  width=\dimexpr(\linewidth-\panelgap)/2\relax,
  before upper={\colorlet{panel-ink}{#2}\colorlet{panel-muted}{#2!68!#1}\color{panel-ink}%
    {\fontsize{6}{7}\tracked\color{panel-muted}\MakeUppercase{#3}\par}\vspace{2.2mm}}}
% \panelpair[row gap]{columns}{Porcelain cells}{Dusk cells}
\newcommand\panelpair[4][3mm]{%
  \par\noindent{\setlength\rowgap{#1}%
  \begin{revpanel}{porcelain}{porcelain-ink}{Porcelain}\setlength\cellw{\dimexpr\linewidth/#2\relax}#3\end{revpanel}%
  \hfill
  \begin{revpanel}{dusk}{dusk-ink}{Dusk}\setlength\cellw{\dimexpr\linewidth/#2\relax}#4\end{revpanel}}\par}
\newcommand\specbreak{\par\vspace{\rowgap}}

% ---------------------------------------------------------------- specimens
% \img{file}{px}: a drawing at its pixel height.
\newcommand\img[2]{\includegraphics[height=#2\px]{#1}}
% \rung{drawing}{size}: one step of the ladder, its size underneath.
\newcommand\rung[2]{\begin{tabular}[b]{@{}c@{}}#1\\[0.5mm]{\fontsize{5.5}{6}\selectfont\color{panel-muted}#2}\end{tabular}}
\newcommand\rungsep{\hspace{2.5mm}}
\newcommand\ladder[1]{#1}
% \spec{hero box height}{hero}{ladder}{name}{note}
\newcommand\spec[5]{%
  \begin{minipage}[t]{\cellw}\vspace{0pt}\centering
    \parbox[c][#1][c]{\cellw}{\centering#2}\par\vspace{1.2mm}
    \ladder{#3}\par\vspace{1.1mm}
    \parbox[t]{\dimexpr\cellw-2mm\relax}{\centering
      {\fontsize{7.3}{8.8}\semibold #4\par}%
      \if\relax\detokenize{#5}\relax\else
        \vspace{0.3mm}{\fontsize{6.1}{7.4}\selectfont\color{panel-muted}#5\par}\fi}
  \end{minipage}}
% A smaller caption for dense pages (the flags).
\newcommand\specxs[5]{%
  \begin{minipage}[t]{\cellw}\vspace{0pt}\centering
    \parbox[c][#1][c]{\cellw}{\centering#2}\par\vspace{0.9mm}
    \ladder{#3}\par\vspace{0.7mm}
    \parbox[t]{\dimexpr\cellw-1mm\relax}{\centering
      {\fontsize{6}{6.9}\semibold #4\par}%
      {\fontsize{5.4}{6.2}\selectfont\color{panel-muted}#5\par}}
  \end{minipage}}
% A cell across the whole panel (the wordmark).
\newcommand\specwide[5]{{\setlength\cellw{\linewidth}\spec{#1}{#2}{#3}{#4}{#5}}}

% ---------------------------------------------------------------- tables, tags, code
\newcommand\code[1]{\tikz[baseline=(c.base)]\node[fill=code-ground, rounded corners=0.8mm,
  inner xsep=1mm, inner ysep=0.5mm](c){\fontsize{6.6}{7}\ttfamily\color{beonux-black}#1};}
\newcommand\revtag[2]{\tikz[baseline=(t.base)]\node[fill=#1, text=white, rounded corners=1.2mm,
  inner xsep=1.6mm, inner ysep=0.5mm](t){\fontsize{5.6}{6}\tracked #2};}
\newcommand\tagkeep{\revtag{keep}{KEEP}}
\newcommand\tagreplace{\revtag{replace}{REPLACE}}
\newcommand\swatch[1]{{\definecolor{sw}{HTML}{#1}\tikz[baseline=-0.35mm]
  \fill[sw, rounded corners=0.5mm](0,-0.25mm) rectangle (2.6mm,2.35mm);}\hspace{1.4mm}}
% Spec tables: a semibold muted header on an ink rule, hairlines between rows.
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\newenvironment{spectable}[1]
  {\par\fontsize{7.3}{9.6}\selectfont\setlength\tabcolsep{2mm}\arrayrulecolor{beonux-black}%
   \tabularx{\linewidth}{@{}#1@{}}}
  {\endtabularx\par}
\newcommand\spechead[1]{{\semibold\color{lede}#1}}
\newcommand\specheadrule{\\[-0.4mm]\arrayrulecolor{beonux-black}\specialrule{0.6pt}{1.2mm}{1.3mm}}
\newcommand\specrow{\\\arrayrulecolor{hair}\specialrule{0.4pt}{1.2mm}{1.3mm}}
\newcommand\specend{\\\arrayrulecolor{hair}\specialrule{0.4pt}{1.2mm}{0pt}}

% ---------------------------------------------------------------- cover
% \reviewcover{wallpaper or empty}{symbol}{wordmark}{title}{lede}
% The splash of the workbook's cover, measured on its page 1.
\newcommand\coverground[1]{%
  \IfFileExists{#1}
    {\begin{scope}
       \clip (current page.south west) rectangle (current page.north east);
       \node[inner sep=0pt] at (current page.center)
         {\includegraphics[height=\paperheight]{#1}};
     \end{scope}}
    {\shade[top color=cover-ground!70!black, bottom color=cover-ground!80!teal!40!dusk,
       middle color=cover-ground]
       (current page.south west) rectangle (current page.north east);
     \foreach \y/\o in {40/0.30, 85/0.22, 130/0.16, 170/0.12}
       \fill[white, opacity=\o*0.25]
         ([yshift=-\y mm]current page.north west) .. controls +(110mm,18mm) and +(-90mm,-14mm)
         .. ([yshift=-\y mm+34mm]current page.north east) |- (current page.north west) -- cycle;}}
\newcommand\reviewcover[5]{%
  \thispagestyle{empty}\setcounter{page}{0}%
  \begin{tikzpicture}[remember picture, overlay]
    \fill[cover-ground] (current page.south west) rectangle (current page.north east);
    \coverground{#1}
    \node[anchor=north west, inner sep=0pt] at ([xshift=24.4mm, yshift=-22mm]current page.north west)
      {\includegraphics[height=11.9mm]{#2}};
    \node[anchor=base west, inner sep=0pt, align=left, text=white,
      font=\fontsize{60}{62.4}\bfseries\addfontfeatures{LetterSpace=-3.5}]
      at ([xshift=24.4mm, yshift=-119.2mm]current page.north west) {#4}; % base: the last line's
    \node[anchor=north west, inner sep=0pt, text width=150mm, align=left, text=cover-lede,
      font=\fontsize{13}{19}\selectfont]
      at ([xshift=24.4mm, yshift=-128.4mm]current page.north west) {#5};
    \node[anchor=south west, inner sep=0pt] at ([xshift=24.4mm, yshift=19.7mm]current page.south west)
      {\includegraphics[height=3.5mm]{#3}};
    \node[anchor=base east, inner sep=0pt, text=cover-lede, font=\fontsize{7.5}{9}\selectfont]
      at ([xshift=-24.2mm, yshift=19.9mm]current page.south east)
      {Version \@reviewversion\space\textperiodcentered\space\@reviewdate\space
       \textperiodcentered\space companion to the Build Workbook 0.0.2};
  \end{tikzpicture}%
  \null\clearpage}

\endinput
