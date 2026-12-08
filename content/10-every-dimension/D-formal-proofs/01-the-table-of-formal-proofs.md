---
title: The table of formal proofs
nodes: []
sources: []
status: drafted
drafted_by: shb formal
reviewed_by: []
---
## The table of formal proofs

<!-- Written by python -m shb formal --write from the map and its Lean records. Do not edit by hand. -->

Table D.1.1 has one row for each theorem, proposition, lemma and corollary of the book, in the order of the book. It gives the node of the result, the names of its formal statements, and the state of the formal proof. A result is *proved* if its formal proof is complete and uses no axioms beyond the three standard ones, propositional extensionality, the axiom of choice and the soundness of quotients. It is *proved from named hypotheses* if the same holds for a formal statement that assumes hypotheses which its node names, such as one of the Statements. It is *stated* if the formal statement exists and its proof does not, and *missing* if there is no formal statement yet. Table D.1.2 counts the states in each chapter.

**Table D.1.1 (the formal proofs).**

| Result | Node | Lean | State |
|---|---|---|---|
| Proposition 1.1.5 | SG00000022 | `Singularity.Algebra.isRegularLocalRing_iff_isIntegrallyClosed` | proved |
| Theorem 1.1.6 | SG0V100102 | none | missing |
| Proposition 1.2.8 | SG0V100107 | none | missing |
| Proposition 1.2.10 | SG0V100108 | none | missing |
| Proposition 1.3.3 | SG0V10010C | none | missing |
| Theorem 1.3.5 | SG0V10010B | none | missing |
| Proposition 1.4.2 | SG00000018 | `Singularity.Examples.narasimhan` | proved |
| Proposition 1.4.6 | SG0V10010R | `Singularity.seriesResidualOrderAlong_pointChart_map_le` | proved |
| Theorem 1.5.1 | SG0000001A | `Singularity.Curves.resolutionInDim_one` | proved |
| Theorem 1.5.2 | SG0000001B | `Singularity.ResolutionInDim` | stated |
| Theorem 1.5.4 | SG0000001D | `Singularity.ResolutionInDim` | stated |
| Theorem 1.5.5 | SG0000001K | `Singularity.deJongAlteration` | stated |
| Theorem 1.5.6 | SG0000001M | `Singularity.exists_regular_alteration_coprime` | missing |
| Theorem 1.5.7 | SG0000001N | `Singularity.exists_regular_p_alteration` | missing |
| Theorem 1.5.9 | SG0V10010E | none | missing |
| Theorem 1.6.4 | SG0V10010M | `Singularity.resolution_of_statements` | proved from named hypotheses |
| Corollary 1.6.5 | SG0V10010N | `Singularity.resolution_of_perfect` | proved from named hypotheses |
| Theorem 1.6.6 | SG0V10010P | `Singularity.resolution_of_FU_of_statements` | proved from named hypotheses |
| Proposition 2.1.3 | SG0000004E | none | missing |
| Proposition 2.2.1 | SG0V100203 | none | missing |
| Proposition 2.2.5 | SG0V100206 | none | missing |
| Proposition 2.5.2 | SG0V100207 | none | missing |
| Proposition 3.1.4 | SG0V100304 | none | missing |
| Theorem 3.2.3 | SG0V100307 | none | missing |
| Theorem 3.2.4 | SG0V100308 | none | missing |
| Proposition 3.2.5 | SG0V100309 | `Singularity.isPBasis_iff_isTranscendenceBasis_and_isSeparable` | proved |
| Lemma 3.2.6 | SG0V10030A | none | missing |
| Theorem 3.2.7 | SG0V10030B | none | missing |
| Corollary 3.2.10 | SG0V10030C | `Singularity.preservesPIndep_of_algebraicIndependent` | proved |
| Lemma 3.2.11 | SG0V10030D | none | missing |
| Theorem 3.3.4 | SG0V10030H | none | missing |
| Theorem 3.3.5 | SG0V10030J | `Singularity.IsRingPBasis.existsUnique_ringHom_mvPowerSeries` | proved |
| Theorem 3.3.6 | SG0V10030K | none | missing |
| Proposition 3.3.7 | SG0V10030M | none | missing |
| Proposition 3.4.2 | SG0V10030P | none | missing |
| Theorem 3.4.3 | SG0000000N | `Singularity.Algebra.isRegularLocalRing_iff_flat_frobenius` | proved |
| Theorem 3.4.4 | SG0V10030Q | `Singularity.isRingPBasis_sumElim_of_isFFinite` | proved |
| Theorem 3.4.5 | SG0V10030R | `Singularity.Algebra.KunzExcellence` | stated |
| Theorem 3.5.2 | SG0000000P | `Singularity.cohen_structure` | proved |
| Theorem 3.5.3 | SG0V10030T | none | missing |
| Proposition 3.5.4 | SG0V10030V | none | missing |
| Theorem 3.6.2 | SG0V10030X | none | missing |
| Proposition 3.6.3 | SG0V10030Y | none | missing |
| Proposition 3.6.4 | SG0V10030Z | none | missing |
| Proposition 4.1.4 | SG0V100404 | `Singularity.Monomialization.ringKrullDim_eq_valuationRank` | proved |
| Theorem 4.1.5 | SG0V100405 | `Singularity.Monomialization.chevalley_extension` | proved |
| Theorem 4.2.3 | SG0V100408 | `Singularity.Monomialization.subsingleton_isCenter_of_isSeparated`, `Singularity.Monomialization.existsUnique_isCenter_of_isProper_spec` | proved |
| Proposition 4.2.4 | SG0V100409 | none | missing |
| Proposition 4.2.5 | SG0V10040A | none | missing |
| Theorem 4.2.6 | SG0000000X | `Singularity.ZariskiRiemann.compactSpace` | proved |
| Theorem 4.3.2 | SG0V10040C | none | missing |
| Theorem 4.3.3 | SG0V10040D | `Singularity.localUniformization_abhyankar` | stated |
| Theorem 4.4.3 | SG0V10040F | none | missing |
| Theorem 4.4.4 | SG0V10040G | `Singularity.Monomialization.exists_defect_eq_pow_of_isHenselian` | proved from named hypotheses |
| Proposition 4.4.5 | SG0V10040H | `Singularity.Monomialization.defect_mul` | proved |
| Lemma 4.4.7 | SG0V10040P | `Singularity.Monomialization.exists_basis_valuation_sum_eq` | proved |
| Corollary 4.4.8 | SG0V10040J | `Singularity.Monomialization.exists_forall_valuation_sub_le_of_isDefectlessExtension` | proved |
| Theorem 4.5.3 | SG0V10040M | `Singularity.Monomialization.RamificationTheory` | stated |
| Corollary 4.5.4 | SG0V10040N | `Singularity.Monomialization.IsTame.finrank_eq` | proved from named hypotheses |
| Corollary 4.5.5 | SG0V10040G | `Singularity.Monomialization.exists_defect_eq_pow_of_isHenselian` | proved from named hypotheses |
| Theorem 4.6.4 | SG0V10040V | `Singularity.Monomialization.exists_isPseudoCauchy_isPseudoLimit`, `Singularity.Monomialization.exists_ratFunc_isPseudoLimit` | proved |
| Corollary 4.6.5 | SG0V10040W | `Singularity.Monomialization.exists_isMaximalImmediateExtension` | proved from named hypotheses |
| Proposition 4.6.7 | SG0V10040X | `Singularity.Monomialization.IsAlgebraicallyMaximal.isHenselian`, `Singularity.Monomialization.IsDefectless.isAlgebraicallyMaximal` | proved from named hypotheses |
| Theorem 4.7.3 | SG0V100410 | `Singularity.Monomialization.IsArtinSchreierDefectExtension.tfae`, `Singularity.Monomialization.isDependentDefectExtension_of_pow_mem` | proved from named hypotheses |
| Proposition 4.7.4 | SG0V100411 | `Singularity.Monomialization.IsArtinSchreierDefectExtension.isIndependentDefectExtension_of_perfectRing`, `Singularity.Monomialization.IsArtinSchreierDefectExtension.distanceCut_eq_Iio_of_perfectRing` | proved |
| Proposition 4.7.5 | SG0V100412 | none | missing |
| Lemma 5.1.3 | SG0V100503 | none | missing |
| Theorem 5.1.4 | SG0V100504 | none | missing |
| Theorem 5.1.5 | SG0V100505 | none | missing |
| Theorem 5.1.6 | SG0V100506 | none | missing |
| Theorem 5.2.4 | SG0V10050A | `Singularity.Monomialization.KaplanskyUniqueness` | stated |
| Theorem 5.2.5 | SG0V10050B | `Singularity.Charts.exists_algHom_absVal_eq` | proved from named hypotheses |
| Theorem 5.2.6 | SG0V10050C | `Singularity.Charts.isGaussTuple_single` | proved |
| Theorem 5.3.3 | SG0V10050F | `Singularity.Monomialization.card_roots_filter_le` | proved |
| Theorem 5.3.4 | SG0V10050G | `Singularity.T1CompleteCase.mem_adjoin_of_valuation_sub_lt` | proved |
| Theorem 5.3.5 | SG0V10050H | `Singularity.Monomialization.rel_roots_of_gaussNorm_sub_le` | proved |
| Theorem 5.3.6 | SG0V10050J | `Singularity.Monomialization.frobeniusBarycentre_estimate`, `Singularity.Monomialization.exists_frobeniusBarycentre` | proved |
| Theorem 5.3.7 | SG0V10050K | `Singularity.Charts.distance_perfectClosure_le` | proved from named hypotheses |
| Theorem 5.4.2 | SG0V10050N | `Singularity.isAdditivePoly_iff_isPPolynomial`, `Singularity.prod_X_sub_C_mem_lifts` | proved |
| Theorem 5.4.4 | SG0V10050Q | `Singularity.IsPPolynomial.image_closedDisc` | proved |
| Theorem 5.4.5 | SG0V10050R | `Singularity.AdditiveSeries.ConvergesOn.image_closedDisc` | proved |
| Theorem 6.1.3 | SG0V100602 | none | missing |
| Proposition 6.1.4 | SG0V100603 | none | missing |
| Proposition 6.1.5 | SG0V100604 | none | missing |
| Proposition 6.1.6 | SG0V100605 | none | missing |
| Proposition 6.1.7 | SG0V100606 | none | missing |
| Corollary 6.1.8 | SG0V100607 | none | missing |
| Proposition 6.1.9 | SG0V100608 | `Singularity.ProjectiveBirationalIsBlowup` | stated |
| Theorem 6.2.4 | SG0V10060C | none | missing |
| Proposition 6.2.5 | SG0V10060D | none | missing |
| Theorem 6.2.6 | SG0V10060E | `Singularity.isIntegralOverIdeal_iff_forall_valuation` | proved |
| Corollary 6.2.7 | SG0V10060F | none | missing |
| Theorem 6.2.8 | SG0V10060G | none | missing |
| Proposition 6.2.9 | SG0V10060H | none | missing |
| Proposition 6.2.10 | SG0V10060J | none | missing |
| Proposition 6.2.11 | SG0V10060K | none | missing |
| Proposition 6.3.4 | SG0V10060P | none | missing |
| Theorem 6.3.5 | SG0V10060Q | none | missing |
| Proposition 6.3.6 | SG0V10060R | none | missing |
| Proposition 6.3.7 | SG0V10060S | none | missing |
| Proposition 6.4.4 | SG0V10060X | none | missing |
| Theorem 6.4.5 | SG0V10060Y | none | missing |
| Proposition 6.4.6 | SG0V10060Z | none | missing |
| Theorem 6.5.3 | SG0V100612 | `Singularity.RegularSubdivisionExists`, `Singularity.regularSubdivisionExists` | proved |
| Corollary 6.5.4 | SG0V100613 | none | missing |
| Theorem 6.5.5 | SG0V100614 | `Singularity.PerronZariskiBases`, `Singularity.perronZariskiBases` | proved |
| Theorem 6.5.6 | SG0V100615 | none | missing |
| Theorem 6.5.7 | SG0V100616 | none | missing |
| Proposition 7.1.3 | SG0V100702 | `Singularity.AnPoint.bijective_toSeminorm` | proved |
| Proposition 7.1.4 | SG0V100703 | `Singularity.AnPoint.exists_isEquiv_valuation_of_isTrivialOn` | proved |
| Proposition 7.1.5 | SG0V100704 | `Singularity.AnPoint.exists_isExtension_iff_isCentre` | proved |
| Proposition 7.1.6 | SG0V100705 | `Singularity.BethPoint.exists_idealNorm_eq` | proved |
| Theorem 7.2.3 | SG0V100708 | none | missing |
| Theorem 7.2.4 | SG0V100709 | `Singularity.gaussNorm_mul_of_isGaussRestricted` | proved |
| Proposition 7.2.5 | SG0V10070A | `Singularity.apply_le_monomialNorm`, `Singularity.monomialNorm_algebraMap` | proved |
| Proposition 7.2.6 | SG0V10070B | none | missing |
| Proposition 7.3.4 | SG0V10070F | `Singularity.BethPoint.topology_eq_induced` | proved |
| Theorem 7.3.5 | SG0V10070G | `Singularity.LinkPoint.comapHomeomorph` | proved |
| Proposition 7.3.6 | SG0V10070H | `Singularity.IsPair.range_centre` | proved |
| Theorem 7.3.7 | SG0V10070J | `Singularity.LinkPoint.eq_of_idealNorm_eq` | proved |
| Proposition 7.3.8 | SG0V10070K | `Singularity.LinkPoint.isOpen_setOf_liesOver_centre_mem` | proved |
| Theorem 7.4.1 | SG0V10070M | `Singularity.BethPoint.compactSpace` | proved |
| Lemma 7.4.2 | SG0V10070N | none | missing |
| Corollary 7.4.3 | SG0V10070P | `Singularity.LinkPoint.isInducing_idealNorm_support_le` | proved |
| Corollary 7.4.5 | SG0V10070R | `Singularity.LinkPoint.exists_finite_cover` | proved |
| Theorem 7.5.3 | SG0V10070V | `Singularity.SncLinkTheorem` | stated |
| Proposition 7.5.4 | SG0V10070W | none | missing |
| Theorem 7.5.5 | SG0V10070X | `Singularity.SncLinkDeformationRetract` | stated |
| Theorem 7.6.3 | SG0V100710 | `Singularity.IsPair.link_of_isBlowup`, `Singularity.IsPair.link_of_isNormalizedBlowup` | proved |
| Proposition 7.6.4 | SG0V100711 | `Singularity.LinkPoint.range_reduction` | proved |
| Proposition 7.6.5 | SG0V100712 | `Singularity.StratumBlowupSubdivides` | stated |
| Proposition 7.6.6 | SG0V100713 | `Singularity.IsPair.exists_iso_of_idealNorm_eq` | proved |
| Lemma 8.1.2 | SG0V100801 | none | missing |
| Proposition 8.1.4 | SG0V100805 | none | missing |
| Corollary 8.1.6 | SG0V100806 | none | missing |
| Corollary 8.1.7 | SG0V100807 | none | missing |
| Proposition 8.1.10 | SG0V100808 | `Singularity.NormalOneBlowupInDim.oneBlowupInDim` | proved |
| Proposition 8.2.2 | SG0V10080A | none | missing |
| Lemma 8.2.4 | SG0V10080B | none | missing |
| Lemma 8.4.4 | SG0V10080K | `Singularity.LinkFrame.torusValuation_gauss` | proved |
| Lemma 8.4.5 | SG0V10080M | `Singularity.LinkFrame.levelFibre_eq_singleton` | proved |
| Lemma 8.4.7 | SG0V10080Q | `Singularity.LinkFrame.exists_isStable_stalkIso_chartRing`, `Singularity.LinkFrame.exists_isStable_controlsAt_chartRing` | proved from named hypotheses |
| Proposition 8.4.8 | SG0V10080R | none | missing |
| Theorem 8.5.1 | SG0V10080N | `Singularity.ReductionFFiniteInDim`, `Singularity.oneBlowup_of_propertyRAt` | proved from named hypotheses |
| Corollary 8.5.2 | SG0V10080P | none | missing |
| Proposition 9.1.2 | SG0V100902 | none | missing |
| Theorem 9.1.4 | SG0V100904 | `Singularity.existsUnique_isLogTaylorMap_stalk` | proved |
| Lemma 9.1.5 | SG0V100905 | `Singularity.taylorCoeffIdeal_eq_span_generators` | proved |
| Lemma 9.1.6 | SG0V100906 | none | missing |
| Lemma 9.1.8 | SG0V100907 | `Singularity.KatoBoundarySections` | stated |
| Proposition 9.2.2 | SG0V100909 | `Singularity.GaussChoice.gaussBeth_eq` | proved from named hypotheses |
| Proposition 9.2.4 | SG0V10090B | `Singularity.GaussPointOnLink.controlsAt_iff_exists` | proved from named hypotheses |
| Proposition 9.2.5 | SG0V10090C | `Singularity.GaussPointOnLink.controlsAt_mul_iff` | proved from named hypotheses |
| Lemma 9.3.1 | SG0V10090D | `Singularity.controlsAt_of_pullbackIdealAt_eq_span` | proved from named hypotheses |
| Proposition 9.3.3 | SG0V10090F | `Singularity.controlsAt_of_isLogRefinement` | proved from named hypotheses |
| Proposition 9.3.5 | SG0V10090G | `Singularity.exists_step_taylorIdeal`, `Singularity.exists_isLogRefinement_step` | proved from named hypotheses |
| Lemma 9.3.6 | SG0V10090H | `Singularity.taylorCoeffIdeal_map_le_of_finiteType` | proved from named hypotheses |
| Proposition 9.3.7 | SG0V10090R | none | missing |
| Proposition 9.3.8 | SG0V10090J | `Singularity.exists_commonLogRefinement` | proved from named hypotheses |
| Proposition 9.4.2 | SG0V10090M | none | missing |
| Lemma 9.4.3 | SG0V10090N | `Singularity.isOpen_setOf_liesOver_idealNorm_lt_one` | proved |
| Lemma 9.4.4 | SG0V10090P | `Singularity.setOf_liesOver_centre_mem_subset_interior_visibleSet` | proved from named hypotheses |
| Proposition 9.4.5 | SG0V10090Q | `Singularity.GaussPointOnLink.visibleSet_eq_of_idealNorm_eq` | proved from named hypotheses |
| Lemma 10.1.3 | SG0V101003 | `Singularity.Patching.PatchingSystem.mt_trans` | proved |
| Lemma 10.1.5 | SG0V101005 | none | missing |
| Theorem 10.2.1 | SG0V10100A | `Singularity.Patching.AbstractPatchingTheorem`, `Singularity.Patching.abstractPatchingTheorem` | proved |
| Corollary 10.2.2 | SG0V10100B | `Singularity.Patching.exists_visible_univ` | proved |
| Proposition 10.2.4 | SG0V10100C | `Singularity.Patching.rankOne_patching` | proved |
| Lemma 10.3.1 | SG0V10100D | `Singularity.Patching.PatchingSystem.exists_bump` | proved |
| Lemma 10.3.2 | SG0V10100E | `Singularity.Patching.PatchingSystem.exists_cutoff` | proved |
| Lemma 10.3.4 | SG0V10100F | `Singularity.Patching.PatchingSystem.exists_collar` | proved |
| Lemma 10.3.5 | SG0V10100G | `Singularity.Patching.PatchingSystem.glue_interior` | proved |
| Lemma 10.3.6 | SG0V10100H | `Singularity.Patching.PatchingSystem.slice` | proved |
| Proposition 10.4.2 | SG0V10100K | none | missing |
| Proposition 10.4.3 | SG0V10100M | none | missing |
| Proposition 10.4.4 | SG0V10100N | none | missing |
| Proposition 10.4.5 | SG0V10100P | `Singularity.Patching.PatchingSystem.globalModels_of_hypersurfaceJoin` | proved |
| Lemma 11.1.2 | SG0V101102 | none | missing |
| Proposition 11.1.5 | SG0V101104 | `Singularity.LinkFrame.IsStable.mul` | proved |
| Lemma 11.1.11 | SG0V10110A | none | missing |
| Corollary 11.1.12 | SG0V10110B | none | missing |
| Lemma 11.2.1 | SG0V10110C | `Singularity.lex_induction` | proved |
| Proposition 11.2.3 | SG0V10110E | none | missing |
| Theorem 11.2.4 | SG0V10110F | `Singularity.GlobalROfPropertyRAtFFiniteInDim`, `Singularity.hasGlobalR_of_hasPropertyRAt` | proved from named hypotheses |
| Proposition 11.3.2 | SG0V10110J | none | missing |
| Proposition 11.3.3 | SG0V10110K | `Singularity.LinkFrame.FrameSystem.rationalRank_le_max` | proved |
| Proposition 11.3.6 | SG0V10110P | `Singularity.LinkFrame.FrameSystem.hasGlobalR` | proved |
| Proposition 11.4.1 | SG0V10110Q | `Singularity.LinkFrame.FrameSystem.localBoxAt_of_hasPropertyRAt`, `Singularity.LinkFrame.FrameSystem.chartsNearFibreAt_of_hasPropertyRAt` | proved |
| Proposition 12.1.2 | SG0V101202 | `Singularity.LinkFrame.exists_logRegular_model_of_trivialFrame` | proved |
| Theorem 12.1.3 | SG0V101203 | `Singularity.ToricResolutionOfLogRegular` | stated |
| Proposition 12.1.4 | SG0V101204 | `Singularity.HasGlobalRTrivialFrames.exists_isNormalizedBlowup_regular` | proved from named hypotheses |
| Lemma 12.2.1 | SG0V101205 | none | missing |
| Lemma 12.2.2 | SG0V101206 | `Singularity.IsNormalizedBlowup.exists_isBlowup_integralClosurePowSheaf` | proved |
| Lemma 12.2.4 | SG0V101207 | none | missing |
| Lemma 12.2.5 | SG0V101208 | `Singularity.IsBlowup.of_mul` | proved |
| Proposition 12.2.6 | SG0V101209 | `Singularity.OneBlowup.strongResolution_of_resolution_X1` | proved from named hypotheses |
| Theorem 12.3.1 | SG0V10120A | `Singularity.HasGlobalRTrivialFrames.oneBlowupMonomial` | proved from named hypotheses |
| Lemma 12.3.2 | SG0V10120B | none | missing |
| Lemma 12.3.3 | SG0V100802 | none | missing |
| Lemma 13.1.8 | SG0V101307 | none | missing |
| Proposition 13.1.9 | SG0V101308 | `Singularity.Monomialization.hasLM_of_isTranscendenceBasis` | proved |
| Proposition 13.1.10 | SG0V101309 | none | missing |
| Theorem 13.1.11 | SG0V10130A | none | missing |
| Corollary 13.1.12 | SG0V10130B | `Singularity.Monomialization.hasLocalUniformization_of_lmInDim` | proved from named hypotheses |
| Lemma 13.2.1 | SG0V10130C | `Singularity.Monomialization.hasMonomialDenominators_trans` | proved |
| Proposition 13.2.2 | SG0V10130D | `Singularity.Monomialization.exists_toricRefinement` | proved |
| Proposition 13.2.3 | SG0V10130E | `Singularity.Monomialization.exists_adjChart` | proved |
| Proposition 13.2.4 | SG0V10130F | `Singularity.Monomialization.hasLM_adjoinOne_of_isGaussTuple` | proved |
| Lemma 13.2.5 | SG0V10130G | `Singularity.Monomialization.hasLM_of_oneModel` | proved |
| Proposition 13.3.2 | SG0V10130J | `Singularity.Monomialization.mem_henselizationIn_iff` | proved |
| Lemma 13.3.3 | SG0V10130K | `Singularity.Monomialization.IsRegularLocalChart.standardEtalePresentation` | proved |
| Proposition 13.3.4 | SG0V10130M | `Singularity.Monomialization.isMonomialChart_rootChart` | proved |
| Lemma 13.3.5 | SG0V10130N | `Singularity.Monomialization.hasLM_adjoinOne_of_hasLM` | proved |
| Lemma 13.3.6 | SG0V10130P | `Singularity.Monomialization.IsRegularLocalChart.logDual`, `Singularity.Monomialization.IsRegularLocalChart.eq_logDual` | proved |
| Theorem 13.3.7 | SG0V10130Q | `Singularity.Monomialization.HenselizationInvariance`, `Singularity.Monomialization.henselizationInvariance` | proved |
| Proposition 13.4.2 | SG0V10130S | `Singularity.Monomialization.exists_isNormalForm` | proved |
| Theorem 13.4.3 | SG0V10130T | `Singularity.Monomialization.GeneralizedStability` | stated |
| Corollary 13.4.4 | SG0V10130V | `Singularity.Monomialization.IsNormalForm.henselizationIn_gaussTower_eq` | proved from named hypotheses |
| Theorem 13.4.5 | SG0V10130W | `Singularity.Monomialization.lm_of_corank_eq_zero` | proved from named hypotheses |
| Proposition 13.5.1 | SG0V10130X | `Singularity.Monomialization.valuation_composite` | proved |
| Theorem 13.5.2 | SG0V10130Y | none | missing |
| Corollary 13.5.3 | SG0V10130Z | none | missing |
| Proposition 14.1.1 | SG0V101401 | none | missing |
| Lemma 14.1.2 | SG0V101402 | none | missing |
| Lemma 14.1.3 | SG0V101403 | `Singularity.Monomialization.exists_isAlgebraic_absVal_sub_lt` | proved |
| Proposition 14.1.4 | SG0V101404 | none | missing |
| Lemma 14.2.2 | SG0V101407 | `Singularity.Monomialization.IsTerminalPair.corank_add_one` | proved |
| Lemma 14.2.3 | SG0V101408 | none | missing |
| Lemma 14.2.4 | SG0V101409 | none | missing |
| Lemma 14.3.4 | SG0V10140C | `Singularity.Monomialization.IsTerminalPair.exists_isState` | proved |
| Proposition 14.3.5 | SG0V10140D | `Singularity.Monomialization.hasLM_iff_hasLM_adjoinOne` | proved |
| Theorem 14.4.1 | SG0V10140E | `Singularity.Monomialization.lm_of_corankZero_oneVariable_terminal`, `Singularity.Monomialization.exists_hasLM_of_lmInDim` | proved from named hypotheses |
| Corollary 14.4.2 | SG0V10140F | none | missing |
| Corollary 14.4.3 | SG0V10140G | `Singularity.Monomialization.lmInDim_one`, `Singularity.Monomialization.exists_hasLM_of_trdeg_le_one` | proved from named hypotheses |
| Lemma 15.1.3 | SG0V101503 | `Singularity.Monomialization.IsState.disc_henselizationIn` | proved |
| Lemma 15.1.4 | SG0V101504 | `Singularity.Monomialization.measure_wellFounded` | proved |
| Proposition 15.1.5 | SG0V101505 | `Singularity.Monomialization.IsState.adjoin_algebraic` | proved |
| Theorem 15.2.3 | SG0V101508 | `Singularity.Monomialization.exists_resolvingChart_of_potential_eq_zero` | proved |
| Lemma 15.2.4 | SG0V101509 | `Singularity.Monomialization.resolvingChart_recentre` | proved |
| Proposition 15.3.4 | SG0V10150D | `Singularity.Monomialization.frobeniusBarycentre_estimate` | proved |
| Theorem 15.3.5 | SG0V10150E | `Singularity.Monomialization.exists_frobeniusBarycentre` | proved |
| Corollary 15.3.6 | SG0V10150F | `Singularity.Monomialization.not_isOpenDiscWitness` | proved |
| Proposition 15.3.7 | SG0V10150G | `Singularity.Monomialization.IsMinimalPowerApproximation.distance_le_absVal_sub` | proved |
| Lemma 15.4.4 | SG0V10150M | `Singularity.Monomialization.rootDegreeSum_lt` | proved |
| Theorem 15.4.5 | SG0V10150N | `Singularity.Monomialization.exists_krasnerPair` | proved |
| Proposition 15.4.6 | SG0V10150P | `Singularity.Monomialization.IsState.exists_isKrasnerPair_of_absVal_eq_one` | proved |
| Proposition 15.4.7 | SG0V10150Q | `Singularity.Monomialization.IsState.absVal_lt_one_of_isImmediate` | proved |
| Lemma 15.5.1 | SG0V10150R | `Singularity.Monomialization.resolvingChart_isSmallFor` | proved |
| Lemma 15.5.2 | SG0V10150S | `Singularity.Monomialization.resolvingChartsExist_of_adjoin` | proved |
| Theorem 15.5.3 | SG0V10150T | `Singularity.Monomialization.IsKrasnerPair.resolvingChartsExist_of_tame` | proved |
| Proposition 16.1.3 | SG0V101603 | `Singularity.Monomialization.IsKrasnerPair.of_isIndependentDefect` | proved |
| Theorem 16.2.1 | SG0V101604 | `Singularity.Monomialization.levelZeroDependence_tfae` | proved |
| Corollary 16.2.3 | SG0V101605 | `Singularity.Monomialization.exists_isPowerApproximant_iff_isOpenDiscWitness` | proved |
| Theorem 16.3.2 | SG0V101607 | `Singularity.Monomialization.card_roots_filter_absVal_sub_le` | proved |
| Corollary 16.3.3 | SG0V101608 | `Singularity.Monomialization.IsMinimalPowerApproximation.exists_pot_eq` | proved |
| Theorem 16.4.2 | SG0V10160A | `Singularity.Monomialization.isThickValuation_tfae` | proved |
| Proposition 16.4.3 | SG0V10160B | `Singularity.Monomialization.isThickValuation_iff_residueTrdeg_add_one_eq` | proved |
| Proposition 16.4.5 | SG0V10160D | `Singularity.Monomialization.isThicknessConstant_gaussPBasis` | proved |
| Theorem 16.4.6 | SG0V10160E | `Singularity.Monomialization.PPowerCriterion`, `Singularity.Monomialization.pPowerCriterion` | proved |
| Lemma 16.5.1 | SG0V10160J | `Singularity.Monomialization.absVal_sub_eq_distance_of_not_mem_valueSet` | proved |
| Lemma 16.5.2 | SG0V10160K | `Singularity.Monomialization.exists_unitMonomial` | proved |
| Proposition 16.6.3 | SG0V10160R | `Singularity.Monomialization.IsMinimalPowerApproximation.exists_pot_chain` | proved |
| Lemma 17.1.2 | SG0V101702 | `Singularity.Monomialization.hasBoundedDerivations_iff` | proved |
| Lemma 17.1.4 | SG0V101704 | `Singularity.Monomialization.distance_mul_absVal_derivation_le` | proved |
| Lemma 17.1.5 | SG0V101705 | `Singularity.Monomialization.exists_coeff_bound` | proved |
| Theorem 17.1.6 | SG0V101706 | `Singularity.Monomialization.hasBoundedDerivations_of_coordinateDistance_pos` | proved |
| Proposition 17.1.7 | SG0V101707 | `Singularity.Monomialization.hasBoundedDerivations_iff_exists_isThickValuation` | proved |
| Lemma 17.2.1 | SG0V101708 | `Singularity.Monomialization.exists_separableDescent` | proved |
| Proposition 17.2.2 | SG0V101709 | `Singularity.Monomialization.exists_isTerminalPair_of_coordinateDistance_eq_zero` | proved |
| Theorem 17.2.3 | SG0V10170A | `Singularity.Monomialization.exists_isTerminalPair_of_not_hasBoundedDerivations` | proved |
| Corollary 17.2.4 | SG0V10170B | `Singularity.Monomialization.hasBoundedDerivations_of_corank_eq_zero` | proved |
| Proposition 17.2.12 | SG0V10170V | `Singularity.Monomialization.exists_isTerminalPair_of_isMonomialChart_of_root` | proved |
| Proposition 17.2.13 | SG0V10170W | `Singularity.Monomialization.MonomialChartsFromResolution` | stated |
| Corollary 17.2.14 | SG0V10170X | `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_two`, `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_three` | proved from named hypotheses |
| Lemma 17.3.1 | SG0V10170H | `Singularity.Monomialization.IsKrasnerPair.measure_comp_X_add_C_lt` | proved |
| Theorem 17.3.2 | SG0V10170J | `Singularity.Monomialization.resolvingChartsExist_of_statements` | proved |
| Proposition 17.3.4 | SG0V10170Y | `Singularity.Monomialization.exists_isResolvingChart_of_hasLM` | proved |
| Corollary 17.3.5 | SG0V10170Z | `Singularity.Monomialization.statementOIn_of_lmInDim_succ` | proved |
| Theorem 17.4.1 | SG0V10170K | `Singularity.Monomialization.oneVariableProperty_of_statementO_X` | proved |
| Corollary 17.4.2 | SG0V10170M | none | missing |
| Theorem 17.5.1 | SG0V10170N | none | missing |
| Corollary 17.5.2 | SG0V10170P | none | missing |
| Proposition 17.6.2 | SG0V10170R | `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one` | proved |
| Theorem 17.6.3 | SG0V10170S | none | missing |
| Corollary 17.6.4 | SG0V10170T | none | missing |
| Lemma 18.2.3 | SG0V101803 | `Singularity.map_eq_C_of_perfectRing` | proved |
| Theorem 18.2.4 | SG0V101804 | `Singularity.IsPBasisSet.existsUnique_ringHom_mvPowerSeries` | proved |
| Corollary 18.2.6 | SG0V101806 | none | missing |
| Lemma 18.3.3 | SG0V101809 | `Singularity.HasseSchmidtMap.isIsometricAt_iff` | proved |
| Lemma 18.3.5 | SG0V10180B | `Singularity.HasseSchmidtMap.isApproxFlow_radius_iff` | proved |
| Proposition 18.3.6 | SG0V10180C | none | missing |
| Lemma 18.3.7 | SG0V10180D | `Singularity.HasseSchmidtMap.IsIsometricAt.approxFlow_iterate` | proved |
| Lemma 18.3.8 | SG0V10180E | `Singularity.IsApproximateFlow.frobeniusTwist` | proved |
| Proposition 18.4.1 | SG0V10180H | `Singularity.HasseSchmidtMap.leadingDerivation_ne_zero` | proved |
| Corollary 18.4.2 | SG0V10180J | none | missing |
| Proposition 18.4.4 | SG0V10170R | `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one` | proved |
| Proposition 18.4.5 | SG0V10180K | none | missing |
| Proposition 18.5.4 | SG0V10180N | `Singularity.HasseSchmidtMap.hasseSchmidt_extend_artinSchreier` | proved |
| Proposition 19.1.2 | SG0V101902 | `Singularity.ApproximateAdditiveFlowFFiniteInDim.perfect` | proved |
| Proposition 19.2.1 | SG0V101903 | `Singularity.approximateAdditiveFlowFFiniteInDim_one` | proved |
| Proposition 19.2.2 | SG0V101904 | `Singularity.rank_add_trdeg_eq_of_isAbsolutelyThick_of_discrete` | proved |
| Proposition 19.2.4 | SG0V101906 | `Singularity.defect_frobenius_of_isFunctionField` | proved |
| Theorem 19.2.5 | SG0V101907 | `Singularity.ApproximateAdditiveFlowOver.shift` | proved |
| Theorem 19.2.6 | SG0V101908 | none | missing |
| Proposition 19.2.9 | SG0V101909 | `Singularity.shape_of_rank_add_trdeg_lt` | proved |
| Proposition 19.3.1 | SG0V10190A | none | missing |
| Proposition 19.3.2 | SG0V10190B | none | missing |
| Proposition 19.3.3 | SG0V10190C | none | missing |
| Lemma 20.1.3 | SG0V102003 | `Singularity.Charts.IsMonomialChart.isRegularLocalRing` | proved |
| Lemma 20.1.8 | SG0V102008 | `Singularity.Charts.IsRegularLocalChart.existsUnique_isCoordinateTranslation` | proved |
| Lemma 20.1.9 | SG0V102009 | `Singularity.Charts.IsCoordinateTranslation.isNormNonincreasingAt_iff` | proved |
| Proposition 20.2.2 | SG0V10200A | `Singularity.Charts.exists_algHom_absVal_eq` | proved from named hypotheses |
| Proposition 20.2.4 | SG0V10200C | `Singularity.Charts.isLarge_model`, `Singularity.Charts.exists_isIsometric_of_isGaussTuple` | proved from named hypotheses |
| Lemma 20.2.6 | SG0V10200E | `Singularity.Charts.hensClosure_le_henselization` | proved |
| Lemma 20.2.8 | SG0V10200G | `Singularity.Charts.IsTorusFlow.hasGroupLaw` | proved |
| Lemma 20.2.9 | SG0V10200H | `Singularity.Charts.isGaussTuple_of_isGenericFlow` | proved |
| Lemma 20.3.3 | SG0V10200M | `Singularity.Charts.IsStableAt.toricRefinement` | proved |
| Lemma 20.3.7 | SG0V10200P | none | missing |
| Theorem 20.4.1 | SG0V10200Q | `Singularity.Charts.hasLMWith_gaussExtension` | proved |
| Proposition 20.4.2 | SG0V101308 | `Singularity.Monomialization.hasLM_of_isTranscendenceBasis` | proved |
| Proposition 20.4.3 | SG0V10200R | `Singularity.Charts.HasLMAtAllEmbeddings.image` | proved |
| Proposition 20.4.4 | SG0V10200S | `Singularity.Charts.corankZero_model_etale` | proved from named hypotheses |
| Proposition 20.4.5 | SG0V10200T | `Singularity.Charts.hasLMAtAllEmbeddings_of_statements` | proved from named hypotheses |
| Proposition 20.4.7 | SG0V10200V | none | missing |
| Proposition 21.1.3 | SG0V102103 | `Singularity.StableChartFFiniteInDim.perfect` | proved |
| Corollary 21.1.5 | SG0V102104 | `Singularity.Charts.radius_pos_of_stableChartOver` | proved from named hypotheses |
| Lemma 21.1.7 | SG0V102105 | `Singularity.Charts.IsGenericFlow.exists_extend` | proved from named hypotheses |
| Lemma 21.1.8 | SG0V102106 | `Singularity.Charts.IsNormNonincreasingAt.adjoinTuple` | proved |
| Proposition 21.2.1 | SG0V102107 | `Singularity.Charts.solution_of_torusFlows` | proved |
| Theorem 22.1.1 | SG0V10010M | `Singularity.resolution_of_statements` | proved from named hypotheses |
| Theorem 22.1.3 | SG0V102201 | none | missing |
| Theorem 22.1.4 | SG0V102202 | none | missing |
| Corollary 22.2.1 | SG0V102203 | `Singularity.logResolution_of_statements` | proved from named hypotheses |
| Corollary 22.2.2 | SG0V102204 | `Singularity.monomialPrincipalization_of_statements` | proved from named hypotheses |
| Corollary 22.2.3 | SG0V10010N | `Singularity.resolution_of_perfect` | proved from named hypotheses |
| Corollary 22.2.5 | SG0V102205 | `Singularity.localUniformization_of_statements` | proved from named hypotheses |
| Proposition 22.3.1 | SG0V102206 | `Singularity.rankOneMonomializationRatRankOver_one` | proved |
| Proposition 22.3.2 | SG0V102207 | `Singularity.rankOneMonomializationRatRankOver_two` | proved from named hypotheses |
| Proposition 22.3.4 | SG0V102208 | `Singularity.Monomialization.lmInDim_two` | proved from named hypotheses |
| Corollary 22.3.5 | SG0V102209 | `Singularity.Monomialization.statementO_one` | proved from named hypotheses |
| Lemma 23.1.2 | SG0V102302 | none | missing |
| Proposition 23.1.3 | SG0V102303 | none | missing |
| Theorem 23.1.4 | SG0V102304 | none | missing |
| Proposition 23.1.7 | SG0V102306 | `Singularity.sepHull_spec` | proved |
| Theorem 23.2.2 | SG0V10010P | `Singularity.resolution_of_FU_of_statements` | proved from named hypotheses |
| Proposition 23.2.4 | SG0V102308 | `Singularity.pClosure_spec` | proved |
| Corollary 23.2.5 | SG0V102309 | `Singularity.isFU_iff_exists_pClosure` | proved |
| Proposition 23.2.6 | SG0V10230A | `Singularity.isFU_iff_sepHull_fFinite` | proved |
| Proposition 23.2.7 | SG0V10230B | none | missing |
| Proposition 23.2.9 | SG0V10230C | `Singularity.not_exists_finiteType_separablyPlaced` | proved |
| Proposition 23.2.10 | SG0V10230D | none | missing |
| Proposition 23.3.2 | SG0V10230F | `Singularity.resolution_of_ownHull` | proved from named hypotheses |
| Theorem 23.3.3 | SG0V10230G | `Singularity.not_isFU_laurent` | proved |
| Proposition 23.3.5 | SG0V10230H | none | missing |
| Theorem 23.3.7 | SG0V10230J | `Singularity.resolution_iff_ownHull_infinite` | proved from named hypotheses |
| Proposition 24.1.2 | SG00000018 | `Singularity.Examples.narasimhan` | proved |
| Theorem 24.2.2 | SG00000015 | `Singularity.residualOrderAlong_pointChart_le` | proved |
| Theorem 24.3.1 | SG0000001T | `Singularity.toric_resolution` | missing |
| Proposition 24.4.2 | SG0V102403 | `Singularity.General.G11Arcs.arc_lift_iff` | proved |
| Theorem 24.5.2 | SG0000001K | `Singularity.deJongAlteration` | stated |
| Theorem 24.5.3 | SG0000001M | `Singularity.exists_regular_alteration_coprime` | missing |
| Theorem 24.5.4 | SG0000001N | `Singularity.exists_regular_p_alteration` | missing |
| Theorem 24.6.1 | SG0000001G | `Singularity.localUniformization_inseparable` | stated |
| Theorem 24.6.2 | SG0000001E | `Singularity.localUniformization_abhyankar` | stated |
| Proposition 24.7.1 | SG0V102404 | none | missing |
| Theorem 24.7.3 | SG0000001F | `Singularity.localUniformization_three` | stated |
| Corollary 25.1.1 | SG0V102501 | `Singularity.regularCompactification_of_statements` | proved from named hypotheses |
| Corollary 25.1.2 | SG0V102502 | none | missing |
| Proposition 25.2.5 | SG0V102505 | none | missing |

**Table D.1.2 (the states by chapter).**

| Chapter | Results | proved | proved from named hypotheses | stated | missing |
|---|---|---|---|---|---|
| 1 | 18 | 4 | 3 | 3 | 8 |
| 2 | 4 | 0 | 0 | 0 | 4 |
| 3 | 22 | 6 | 0 | 1 | 15 |
| 4 | 22 | 9 | 6 | 2 | 5 |
| 5 | 15 | 8 | 2 | 1 | 4 |
| 6 | 27 | 3 | 0 | 1 | 23 |
| 7 | 24 | 17 | 0 | 3 | 4 |
| 8 | 13 | 3 | 2 | 0 | 8 |
| 9 | 18 | 3 | 10 | 1 | 4 |
| 10 | 14 | 10 | 0 | 0 | 4 |
| 11 | 11 | 5 | 1 | 0 | 5 |
| 12 | 11 | 3 | 3 | 1 | 4 |
| 13 | 23 | 14 | 3 | 1 | 5 |
| 14 | 12 | 4 | 2 | 0 | 6 |
| 15 | 16 | 16 | 0 | 0 | 0 |
| 16 | 12 | 12 | 0 | 0 | 0 |
| 17 | 23 | 16 | 1 | 1 | 5 |
| 18 | 13 | 9 | 0 | 0 | 4 |
| 19 | 10 | 6 | 0 | 0 | 4 |
| 20 | 16 | 10 | 4 | 0 | 2 |
| 21 | 5 | 3 | 2 | 0 | 0 |
| 22 | 11 | 1 | 8 | 0 | 2 |
| 23 | 15 | 6 | 3 | 0 | 6 |
| 24 | 11 | 3 | 0 | 4 | 4 |
| 25 | 3 | 0 | 1 | 0 | 2 |
| all | 369 | 171 | 51 | 19 | 128 |
