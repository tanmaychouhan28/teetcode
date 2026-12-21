export type CompanyName =
  | 'Amazon'
  | 'Microsoft'
  | 'Google'
  | 'Atlassian'
  | 'Goldman Sachs'
  | 'Adobe';

export type CompanyFilter = 'All' | CompanyName;

export const COMPANIES: CompanyName[] = [
  'Amazon',
  'Microsoft',
  'Google',
  'Atlassian',
  'Goldman Sachs',
  'Adobe',
];

export const COMPANY_FILTERS: CompanyFilter[] = ['All', ...COMPANIES];

export interface CompanyTheme {
  name: CompanyFilter;
  label: string;
  tagline: string;
  accentHex: string;
  spotlightRgba: string;
  navbarBorder: string;
  accentBg: string;
  ideBtnClass: string;
  badgeClass: string;
  pillClass: string;
  tabActiveClass: string;
  tabBadgeTextClass: string;
  sectionBorderClass: string;
  groupBorderClass: string;
  groupHeaderClass: string;
  toolbarBorderClass: string;
  inputFocusBorderClass: string;
  diffActiveClass: string;
  rowHoverClass: string;
  rowTitleHoverClass: string;
  topicHoverBorderClass: string;
  lcHoverClass: string;
  arrowHoverClass: string;
  cardHoverBorderClass: string;
  cardTopLineClass: string;
  iconBoxClass: string;
  progressBarClass: string;
  cardFooterClass: string;
  sectionBannerClass: string;
  sectionBannerTopLineClass: string;
  workspaceTabBorderClass: string;
  workspaceTabTextClass: string;
}

export const COMPANY_THEMES: Record<CompanyFilter, CompanyTheme> = {
  All: {
    name: 'All',
    label: 'All',
    tagline: 'Mixed by Difficulty',
    accentHex: '#22D3EE',
    spotlightRgba: 'rgba(34, 211, 238, 0.07)',
    navbarBorder: 'border-[#06B6D4]/30',
    accentBg: 'bg-[#22D3EE]',
    ideBtnClass: 'bg-[#06B6D4] text-black hover:bg-[#22D3EE]',
    badgeClass: 'bg-[#06B6D4]/15 border-[#06B6D4]/40 text-[#22D3EE]',
    pillClass: 'bg-[#06B6D4]/15 border-[#06B6D4]/30 text-[#67E8F9]',
    tabActiveClass: 'bg-[#06B6D4] text-black font-bold shadow-[0_0_14px_rgba(6,182,212,0.3)]',
    tabBadgeTextClass: 'text-black/80',
    sectionBorderClass: 'border-[#06B6D4]/25',
    groupBorderClass: 'border-[#06B6D4]/20 hover:border-[#22D3EE]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#06B6D4]/[0.07] to-[#1E1E1E] border-[#06B6D4]/15 hover:from-[#06B6D4]/[0.12]',
    toolbarBorderClass: 'border-[#06B6D4]/25',
    inputFocusBorderClass: 'focus:border-[#22D3EE]',
    diffActiveClass: 'bg-[#06B6D4]/20 text-[#22D3EE] font-semibold',
    rowHoverClass: 'hover:bg-[#06B6D4]/[0.06]',
    rowTitleHoverClass: 'group-hover:text-[#22D3EE]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#06B6D4]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#67E8F9] group-hover:border-[#06B6D4]/35',
    arrowHoverClass: 'group-hover:bg-[#06B6D4] group-hover:text-black',
    cardHoverBorderClass: 'hover:border-[#22D3EE]/70 hover:shadow-[0_12px_30px_-12px_rgba(6,182,212,0.22)]',
    cardTopLineClass: 'via-[#22D3EE]',
    iconBoxClass: 'bg-[#06B6D4]/15 border-[#06B6D4]/40 text-[#22D3EE] group-hover:bg-[#06B6D4]/25',
    progressBarClass: 'bg-[#06B6D4]',
    cardFooterClass: 'group-hover:text-[#22D3EE]',
    sectionBannerClass: 'bg-gradient-to-r from-[#06B6D4]/12 via-[#1E2528] to-[#1E1E1E] border-[#06B6D4]/30 hover:border-[#22D3EE]/70 hover:shadow-[0_10px_28px_-10px_rgba(6,182,212,0.28)]',
    sectionBannerTopLineClass: 'via-[#22D3EE]/70',
    workspaceTabBorderClass: 'border-[#22D3EE]',
    workspaceTabTextClass: 'text-[#22D3EE]',
  },
  Amazon: {
    name: 'Amazon',
    label: 'Amazon',
    tagline: 'Orange Theme',
    accentHex: '#FFA116',
    spotlightRgba: 'rgba(255, 161, 22, 0.06)',
    navbarBorder: 'border-[#FFA116]/30',
    accentBg: 'bg-[#FFA116]',
    ideBtnClass: 'bg-[#FFA116] text-black hover:bg-[#FFB03A]',
    badgeClass: 'bg-[#FFA116]/15 border-[#FFA116]/40 text-[#FFA116]',
    pillClass: 'bg-[#FFA116]/10 border-[#FFA116]/30 text-[#FFC266]',
    tabActiveClass: 'bg-[#FFA116] text-black font-bold shadow-[0_0_14px_rgba(255,161,22,0.28)]',
    tabBadgeTextClass: 'text-black/80',
    sectionBorderClass: 'border-[#FFA116]/25',
    groupBorderClass: 'border-[#FFA116]/20 hover:border-[#FFA116]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#FFA116]/[0.07] to-[#1E1E1E] border-[#FFA116]/15 hover:from-[#FFA116]/[0.12]',
    toolbarBorderClass: 'border-[#FFA116]/25',
    inputFocusBorderClass: 'focus:border-[#FFA116]',
    diffActiveClass: 'bg-[#FFA116]/20 text-[#FFA116] font-semibold',
    rowHoverClass: 'hover:bg-[#FFA116]/[0.06]',
    rowTitleHoverClass: 'group-hover:text-[#FFA116]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#FFA116]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#FFC266] group-hover:border-[#FFA116]/35',
    arrowHoverClass: 'group-hover:bg-[#FFA116] group-hover:text-black',
    cardHoverBorderClass: 'hover:border-[#FFA116]/70 hover:shadow-[0_12px_30px_-12px_rgba(255,161,22,0.22)]',
    cardTopLineClass: 'via-[#FFA116]',
    iconBoxClass: 'bg-[#FFA116]/15 border-[#FFA116]/40 text-[#FFA116] group-hover:bg-[#FFA116]/25',
    progressBarClass: 'bg-[#FFA116]',
    cardFooterClass: 'group-hover:text-[#FFA116]',
    sectionBannerClass: 'bg-gradient-to-r from-[#FFA116]/12 via-[#28241E] to-[#1E1E1E] border-[#FFA116]/30 hover:border-[#FFA116]/70 hover:shadow-[0_10px_28px_-10px_rgba(255,161,22,0.28)]',
    sectionBannerTopLineClass: 'via-[#FFA116]/70',
    workspaceTabBorderClass: 'border-[#FFA116]',
    workspaceTabTextClass: 'text-[#FFA116]',
  },
  Microsoft: {
    name: 'Microsoft',
    label: 'Microsoft',
    tagline: 'Azure Blue Theme',
    accentHex: '#60A5FA',
    spotlightRgba: 'rgba(96, 165, 250, 0.07)',
    navbarBorder: 'border-[#3B82F6]/30',
    accentBg: 'bg-[#60A5FA]',
    ideBtnClass: 'bg-[#3B82F6] text-white hover:bg-[#60A5FA]',
    badgeClass: 'bg-[#3B82F6]/15 border-[#3B82F6]/40 text-[#60A5FA]',
    pillClass: 'bg-[#3B82F6]/10 border-[#3B82F6]/30 text-[#93C5FD]',
    tabActiveClass: 'bg-[#3B82F6] text-white font-bold shadow-[0_0_14px_rgba(59,130,246,0.3)]',
    tabBadgeTextClass: 'text-white/85',
    sectionBorderClass: 'border-[#3B82F6]/25',
    groupBorderClass: 'border-[#3B82F6]/20 hover:border-[#60A5FA]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#3B82F6]/[0.07] to-[#1E1E1E] border-[#3B82F6]/15 hover:from-[#3B82F6]/[0.12]',
    toolbarBorderClass: 'border-[#3B82F6]/25',
    inputFocusBorderClass: 'focus:border-[#60A5FA]',
    diffActiveClass: 'bg-[#3B82F6]/25 text-[#93C5FD] font-semibold',
    rowHoverClass: 'hover:bg-[#3B82F6]/[0.07]',
    rowTitleHoverClass: 'group-hover:text-[#60A5FA]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#3B82F6]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#93C5FD] group-hover:border-[#3B82F6]/35',
    arrowHoverClass: 'group-hover:bg-[#3B82F6] group-hover:text-white',
    cardHoverBorderClass: 'hover:border-[#60A5FA]/70 hover:shadow-[0_12px_30px_-12px_rgba(59,130,246,0.22)]',
    cardTopLineClass: 'via-[#60A5FA]',
    iconBoxClass: 'bg-[#3B82F6]/15 border-[#3B82F6]/40 text-[#60A5FA] group-hover:bg-[#3B82F6]/25',
    progressBarClass: 'bg-[#3B82F6]',
    cardFooterClass: 'group-hover:text-[#60A5FA]',
    sectionBannerClass: 'bg-gradient-to-r from-[#3B82F6]/12 via-[#222630] to-[#1E1E1E] border-[#3B82F6]/30 hover:border-[#60A5FA]/70 hover:shadow-[0_10px_28px_-10px_rgba(59,130,246,0.28)]',
    sectionBannerTopLineClass: 'via-[#60A5FA]/70',
    workspaceTabBorderClass: 'border-[#60A5FA]',
    workspaceTabTextClass: 'text-[#60A5FA]',
  },
  Google: {
    name: 'Google',
    label: 'Google',
    tagline: 'Emerald Theme',
    accentHex: '#34D399',
    spotlightRgba: 'rgba(52, 211, 153, 0.07)',
    navbarBorder: 'border-[#10B981]/30',
    accentBg: 'bg-[#34D399]',
    ideBtnClass: 'bg-[#10B981] text-black hover:bg-[#34D399]',
    badgeClass: 'bg-[#10B981]/15 border-[#10B981]/40 text-[#34D399]',
    pillClass: 'bg-[#10B981]/10 border-[#10B981]/30 text-[#6EE7B7]',
    tabActiveClass: 'bg-[#10B981] text-black font-bold shadow-[0_0_14px_rgba(16,185,129,0.28)]',
    tabBadgeTextClass: 'text-black/80',
    sectionBorderClass: 'border-[#10B981]/25',
    groupBorderClass: 'border-[#10B981]/20 hover:border-[#34D399]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#10B981]/[0.07] to-[#1E1E1E] border-[#10B981]/15 hover:from-[#10B981]/[0.12]',
    toolbarBorderClass: 'border-[#10B981]/25',
    inputFocusBorderClass: 'focus:border-[#34D399]',
    diffActiveClass: 'bg-[#10B981]/20 text-[#34D399] font-semibold',
    rowHoverClass: 'hover:bg-[#10B981]/[0.06]',
    rowTitleHoverClass: 'group-hover:text-[#34D399]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#10B981]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#6EE7B7] group-hover:border-[#10B981]/35',
    arrowHoverClass: 'group-hover:bg-[#10B981] group-hover:text-black',
    cardHoverBorderClass: 'hover:border-[#34D399]/70 hover:shadow-[0_12px_30px_-12px_rgba(16,185,129,0.22)]',
    cardTopLineClass: 'via-[#34D399]',
    iconBoxClass: 'bg-[#10B981]/15 border-[#10B981]/40 text-[#34D399] group-hover:bg-[#10B981]/25',
    progressBarClass: 'bg-[#10B981]',
    cardFooterClass: 'group-hover:text-[#34D399]',
    sectionBannerClass: 'bg-gradient-to-r from-[#10B981]/12 via-[#1E2A26] to-[#1E1E1E] border-[#10B981]/30 hover:border-[#34D399]/70 hover:shadow-[0_10px_28px_-10px_rgba(16,185,129,0.28)]',
    sectionBannerTopLineClass: 'via-[#34D399]/70',
    workspaceTabBorderClass: 'border-[#34D399]',
    workspaceTabTextClass: 'text-[#34D399]',
  },
  Atlassian: {
    name: 'Atlassian',
    label: 'Atlassian',
    tagline: 'Cobalt Sky Theme',
    accentHex: '#38BDF8',
    spotlightRgba: 'rgba(14, 165, 233, 0.07)',
    navbarBorder: 'border-[#0EA5E9]/30',
    accentBg: 'bg-[#38BDF8]',
    ideBtnClass: 'bg-[#0EA5E9] text-black hover:bg-[#38BDF8]',
    badgeClass: 'bg-[#0EA5E9]/15 border-[#0EA5E9]/40 text-[#38BDF8]',
    pillClass: 'bg-[#0EA5E9]/10 border-[#0EA5E9]/30 text-[#7DD3FC]',
    tabActiveClass: 'bg-[#0EA5E9] text-black font-bold shadow-[0_0_14px_rgba(14,165,233,0.28)]',
    tabBadgeTextClass: 'text-black/80',
    sectionBorderClass: 'border-[#0EA5E9]/25',
    groupBorderClass: 'border-[#0EA5E9]/20 hover:border-[#38BDF8]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#0EA5E9]/[0.07] to-[#1E1E1E] border-[#0EA5E9]/15 hover:from-[#0EA5E9]/[0.12]',
    toolbarBorderClass: 'border-[#0EA5E9]/25',
    inputFocusBorderClass: 'focus:border-[#38BDF8]',
    diffActiveClass: 'bg-[#0EA5E9]/20 text-[#38BDF8] font-semibold',
    rowHoverClass: 'hover:bg-[#0EA5E9]/[0.06]',
    rowTitleHoverClass: 'group-hover:text-[#38BDF8]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#0EA5E9]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#7DD3FC] group-hover:border-[#0EA5E9]/35',
    arrowHoverClass: 'group-hover:bg-[#0EA5E9] group-hover:text-black',
    cardHoverBorderClass: 'hover:border-[#38BDF8]/70 hover:shadow-[0_12px_30px_-12px_rgba(14,165,233,0.22)]',
    cardTopLineClass: 'via-[#38BDF8]',
    iconBoxClass: 'bg-[#0EA5E9]/15 border-[#0EA5E9]/40 text-[#38BDF8] group-hover:bg-[#0EA5E9]/25',
    progressBarClass: 'bg-[#0EA5E9]',
    cardFooterClass: 'group-hover:text-[#38BDF8]',
    sectionBannerClass: 'bg-gradient-to-r from-[#0EA5E9]/12 via-[#1D2830] to-[#1E1E1E] border-[#0EA5E9]/30 hover:border-[#38BDF8]/70 hover:shadow-[0_10px_28px_-10px_rgba(14,165,233,0.28)]',
    sectionBannerTopLineClass: 'via-[#38BDF8]/70',
    workspaceTabBorderClass: 'border-[#38BDF8]',
    workspaceTabTextClass: 'text-[#38BDF8]',
  },
  'Goldman Sachs': {
    name: 'Goldman Sachs',
    label: 'Goldman Sachs',
    tagline: 'Gold Theme',
    accentHex: '#FACC15',
    spotlightRgba: 'rgba(250, 204, 21, 0.06)',
    navbarBorder: 'border-[#EAB308]/30',
    accentBg: 'bg-[#FACC15]',
    ideBtnClass: 'bg-[#EAB308] text-black hover:bg-[#FACC15]',
    badgeClass: 'bg-[#EAB308]/15 border-[#EAB308]/40 text-[#FACC15]',
    pillClass: 'bg-[#EAB308]/10 border-[#EAB308]/30 text-[#FDE047]',
    tabActiveClass: 'bg-[#EAB308] text-black font-bold shadow-[0_0_14px_rgba(234,179,8,0.28)]',
    tabBadgeTextClass: 'text-black/80',
    sectionBorderClass: 'border-[#EAB308]/25',
    groupBorderClass: 'border-[#EAB308]/20 hover:border-[#FACC15]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#EAB308]/[0.07] to-[#1E1E1E] border-[#EAB308]/15 hover:from-[#EAB308]/[0.12]',
    toolbarBorderClass: 'border-[#EAB308]/25',
    inputFocusBorderClass: 'focus:border-[#FACC15]',
    diffActiveClass: 'bg-[#EAB308]/20 text-[#FACC15] font-semibold',
    rowHoverClass: 'hover:bg-[#EAB308]/[0.06]',
    rowTitleHoverClass: 'group-hover:text-[#FACC15]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#EAB308]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#FDE047] group-hover:border-[#EAB308]/35',
    arrowHoverClass: 'group-hover:bg-[#EAB308] group-hover:text-black',
    cardHoverBorderClass: 'hover:border-[#FACC15]/70 hover:shadow-[0_12px_30px_-12px_rgba(234,179,8,0.22)]',
    cardTopLineClass: 'via-[#FACC15]',
    iconBoxClass: 'bg-[#EAB308]/15 border-[#EAB308]/40 text-[#FACC15] group-hover:bg-[#EAB308]/25',
    progressBarClass: 'bg-[#EAB308]',
    cardFooterClass: 'group-hover:text-[#FACC15]',
    sectionBannerClass: 'bg-gradient-to-r from-[#EAB308]/12 via-[#29261C] to-[#1E1E1E] border-[#EAB308]/30 hover:border-[#FACC15]/70 hover:shadow-[0_10px_28px_-10px_rgba(234,179,8,0.28)]',
    sectionBannerTopLineClass: 'via-[#FACC15]/70',
    workspaceTabBorderClass: 'border-[#FACC15]',
    workspaceTabTextClass: 'text-[#FACC15]',
  },
  Adobe: {
    name: 'Adobe',
    label: 'Adobe',
    tagline: 'Crimson Red Theme',
    accentHex: '#F87171',
    spotlightRgba: 'rgba(239, 68, 68, 0.07)',
    navbarBorder: 'border-[#EF4444]/30',
    accentBg: 'bg-[#F87171]',
    ideBtnClass: 'bg-[#EF4444] text-white hover:bg-[#F87171]',
    badgeClass: 'bg-[#EF4444]/15 border-[#EF4444]/40 text-[#F87171]',
    pillClass: 'bg-[#EF4444]/10 border-[#EF4444]/30 text-[#FCA5A5]',
    tabActiveClass: 'bg-[#EF4444] text-white font-bold shadow-[0_0_14px_rgba(239,68,68,0.3)]',
    tabBadgeTextClass: 'text-white/85',
    sectionBorderClass: 'border-[#EF4444]/25',
    groupBorderClass: 'border-[#EF4444]/20 hover:border-[#F87171]/45',
    groupHeaderClass: 'bg-gradient-to-r from-[#EF4444]/[0.07] to-[#1E1E1E] border-[#EF4444]/15 hover:from-[#EF4444]/[0.12]',
    toolbarBorderClass: 'border-[#EF4444]/25',
    inputFocusBorderClass: 'focus:border-[#F87171]',
    diffActiveClass: 'bg-[#EF4444]/20 text-[#FCA5A5] font-semibold',
    rowHoverClass: 'hover:bg-[#EF4444]/[0.06]',
    rowTitleHoverClass: 'group-hover:text-[#F87171]',
    topicHoverBorderClass: 'border-[#333333] group-hover:border-[#EF4444]/30',
    lcHoverClass: 'text-[#71717A] border-[#2C2C2C] group-hover:text-[#FCA5A5] group-hover:border-[#EF4444]/35',
    arrowHoverClass: 'group-hover:bg-[#EF4444] group-hover:text-white',
    cardHoverBorderClass: 'hover:border-[#F87171]/70 hover:shadow-[0_12px_30px_-12px_rgba(239,68,68,0.22)]',
    cardTopLineClass: 'via-[#F87171]',
    iconBoxClass: 'bg-[#EF4444]/15 border-[#EF4444]/40 text-[#F87171] group-hover:bg-[#EF4444]/25',
    progressBarClass: 'bg-[#EF4444]',
    cardFooterClass: 'group-hover:text-[#F87171]',
    sectionBannerClass: 'bg-gradient-to-r from-[#EF4444]/12 via-[#2B1F20] to-[#1E1E1E] border-[#EF4444]/30 hover:border-[#F87171]/70 hover:shadow-[0_10px_28px_-10px_rgba(239,68,68,0.28)]',
    sectionBannerTopLineClass: 'via-[#F87171]/70',
    workspaceTabBorderClass: 'border-[#F87171]',
    workspaceTabTextClass: 'text-[#F87171]',
  },
};

export function getCompanyTheme(company?: string | null): CompanyTheme {
  if (company && company in COMPANY_THEMES) {
    return COMPANY_THEMES[company as CompanyFilter];
  }
  return COMPANY_THEMES.Amazon;
}
