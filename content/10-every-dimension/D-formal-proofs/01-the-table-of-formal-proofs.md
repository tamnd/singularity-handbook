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

Table D.1.1 has one row for each theorem, proposition, lemma and corollary of the book, in the order of the book. It gives the node of the result, the names of its formal statements, and the state of the formal proof. A result is *proved* if its formal proof is complete and uses no axioms beyond the three standard ones, propositional extensionality, the axiom of choice and the soundness of quotients. It is *proved from named hypotheses* if the same holds for a formal statement that assumes hypotheses which its node names, such as one of the Statements. It is *partial* if there is no formal statement of the whole result, but the Lean paragraph after its Node line names formal declarations for some of its parts; the row lists those declarations. It is *stated* if the formal statement exists and its proof does not, and *missing* if there is no formal statement yet. Table D.1.2 counts the states in each chapter. Table D.1.3 gives, for each result proved from named hypotheses, those hypotheses by their numbers in the book, and marks as open each that the book does not prove: a Statement, a Conjecture or a Question. In Table D.1.1 the state of such a result links to Table D.1.3. Some of the Lean names are declarations of Mathlib, at the version of Mathlib that the formal proofs use.

**Table D.1.1 (the formal proofs).**

| Result | Node | Lean | State |
|---|---|---|---|
| Proposition 1.1.5 | SG00000022 | `Singularity.Algebra.isRegularLocalRing_iff_isIntegrallyClosed` | proved |
| Theorem 1.1.6 | SG0V100102 | `Singularity.Curves.isResolution_reducedNormalizationHom_of_isExcellent` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 1.2.8 | SG0V100107 | `Singularity.IsStrongResolution.proper`, `Singularity.IsBlowup.isIso_restrict_supportCompl`, `Singularity.IsBlowup.dense_preimage_supportCompl`, `Singularity.IsStrongResolution.support_eq_compl_regularLocus`, `Singularity.IsStrongResolution.isResolution`, `Singularity.IsStrongResolution.exists_isSncDivisor_preimage_singularLocus` | proved |
| Proposition 1.2.10 | SG0V100108 | `Singularity.OneBlowup.exists_eq_unit_mul_prod_pow_of_radical_eq` | proved |
| Proposition 1.3.3 | SG0V10010C | `Singularity.notMem_pow_succ_of_iterate_pderiv_notMem`, `Singularity.iterate_pred_pderiv_mem_of_mem_pow`, `Singularity.eval_iterate_pred_pderiv_eq_zero`, `Singularity.iterate_pred_pderiv_ne_C`, `Singularity.isRegularLocalRing_maximalContact`, `Singularity.notMem_localization_pow_succ_of_iterate_pderiv_notMem`, `Singularity.iterate_pred_pderiv_mem_of_mem_localization_pow`, `Singularity.maximalContact_of_charZero`, `Singularity.IsMaximalContact`, `Singularity.MaximalContactCharZero` | partial |
| Theorem 1.3.5 | SG0V10010B | `Singularity.strongResolution_charZero` | stated |
| Proposition 1.4.2 | SG00000018 | `Singularity.Examples.narasimhan` | proved |
| Proposition 1.4.6 | SG0V10010R | `Singularity.seriesResidualOrderAlong_pointChart_map_le` | proved |
| Theorem 1.5.1 | SG0000001A | `Singularity.Curves.resolutionInDim_one` | proved |
| Theorem 1.5.2 | SG0000001B | `Singularity.ResolutionInDim` | stated |
| Theorem 1.5.4 | SG0000001D | `Singularity.ResolutionInDim` | stated |
| Theorem 1.5.5 | SG0000001K | `Singularity.deJongAlteration` | stated |
| Theorem 1.5.6 | SG0000001M | `Singularity.exists_regular_alteration_coprime` | stated |
| Theorem 1.5.7 | SG0000001N | `Singularity.exists_regular_p_alteration` | stated |
| Theorem 1.5.9 | SG0V10010E | `Singularity.hasLocalUniformization_of_isAbhyankarValuation_of_finrank_residueField_eq`, `Singularity.T6AbhyankarCell.hasLocalUniformization_abhyankar_algClosed`, `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` | partial |
| Theorem 1.6.4 | SG0V10010M | `Singularity.resolution_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 1.6.5 | SG0V10010N | `Singularity.resolution_of_perfect` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 1.6.6 | SG0V10010P | `Singularity.resolution_of_FU_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 2.1.3 | SG0V100208 | `Singularity.IsResolution.isIntegral`, `Singularity.IsResolution.isIso_functionFieldMap`, `Singularity.IsResolution.exists_isCenter_of_isCenter`, `Singularity.IsResolution.exists_isCenter_of_isProper` | proved |
| Proposition 2.2.1 | SG0V100203 | `Singularity.ZariskiRiemann.mem_of_le_of_mem_isOpen`, `Singularity.ZariskiRiemann.not_t2Space_of_lt` | proved |
| Proposition 2.2.5 | SG0V100206 | `Singularity.compactSpace_affineNormalizedLink`, `Singularity.t2Space_affineNormalizedLink` | proved |
| Proposition 2.5.2 | SG0V100207 | `Singularity.DFourOneIdeal.zeroLocus_mul_idealJ`, `Singularity.DFourOneIdeal.eq_zero_of_singular`, `Singularity.DFourOneIdeal.irreducible_f`, `Singularity.DFourOneIdeal.isDomain_quotient_f`, `Singularity.DFourOneIdeal.sq_ne_cube_add_cube`, `Singularity.DFourOneIdeal.chart_singular`, `Singularity.DFourOneIdeal.chart_singular_roots`, `Singularity.DFourOneIdeal.chart_three_regular`, `Singularity.DFourOneIdeal.local_form`, `Singularity.DFourOneIdeal.blowup_chart_one`, `Singularity.DFourOneIdeal.blowup_chart_two`, `Singularity.DFourOneIdeal.blowup_chart_three`, `Singularity.DFourOneIdeal.boundary_crossing`, `Singularity.DFourOneIdeal.idealJ_chart`, `Singularity.DFourOneIdeal.mul_idealJ_chart`, `Singularity.DFourOneIdeal.idealJ_chart_three`, `Singularity.DFourOneIdeal.comap_idealJ_eq`, `Singularity.exists_eq_pow_mul_of_charts`, `Singularity.DFourOneIdeal.exists_iso_blowup_mul_idealJ`, `Singularity.Algebra.isRegularLocalRing_localization`, `Singularity.IsIdealOfDivisor`, `Singularity.IsIdealOfDivisor.unique`, `Singularity.ordAt_eq_of_stalkIdeal_eq_monomial`, `Singularity.isIdealOfDivisor_of_monomial`, `Singularity.ordAt_eq_boundaryMultiplicity`, `Singularity.ordAt_eq_zero_of_notMem_support`, `Singularity.boundaryDualGraph`, `Singularity.DFourOneIdeal.max_eq_and_le_of_link`, `Singularity.DFourOneIdeal.seminorm_le_of_link`, `Singularity.DFourOneIdeal.eq_of_lt_of_link`, `Singularity.DFourOneIdeal.not_lt_and_lt_of_link`, `Singularity.DFourOneIdeal.forall_not_lt_iff_of_link`, `Singularity.DFourOneIdeal.seminorm_cube_add_cube_iff_of_link`, `Singularity.DFourOneIdeal.lt_one_iff_of_chart`, `Singularity.DFourOneIdeal.le_of_chart`, `Singularity.DFourOneIdeal.seminorm_x_of_chart`, `Singularity.DFourOneIdeal.seminorm_y_of_chart`, `Singularity.DFourOneIdeal.seminorm_z_of_chart`, `Singularity.DFourOneIdeal.seminorm_x_of_blowup`, `Singularity.DFourOneIdeal.seminorm_y_of_blowup`, `Singularity.DFourOneIdeal.seminorm_z_of_blowup`, `Singularity.DFourOneIdeal.seminorm_linear_of_blowup`, `Singularity.DFourOneIdeal.forall_not_lt_of_divisorE`, `Singularity.DFourOneIdeal.lt_of_divisorF`, `Singularity.DFourOneIdeal.seminormE`, `Singularity.DFourOneIdeal.seminormF`, `Singularity.DFourOneIdeal.seminormE_x`, `Singularity.DFourOneIdeal.seminormE_y`, `Singularity.DFourOneIdeal.seminormE_z`, `Singularity.DFourOneIdeal.seminormF_x`, `Singularity.DFourOneIdeal.seminormF_y`, `Singularity.DFourOneIdeal.seminormF_z`, `Singularity.DFourOneIdeal.seminormF_linear`, `Singularity.DFourOneIdeal.seminormE_mem`, `Singularity.DFourOneIdeal.seminormF_mem`, `Singularity.DFourOneIdeal.surface`, `Singularity.DFourOneIdeal.linkU`, `Singularity.DFourOneIdeal.linkC`, `Singularity.DFourOneIdeal.isOpen_linkU`, `Singularity.DFourOneIdeal.isClosed_linkC`, `Singularity.DFourOneIdeal.exists_linkPoint_eq_seminormE`, `Singularity.DFourOneIdeal.exists_linkPoint_eq_seminormF`, `Singularity.DFourOneIdeal.isModel_blowup`, `Singularity.DFourOneIdeal.pointQ`, `Singularity.DFourOneIdeal.reduction_eq_pointQ_iff`, `Singularity.DFourOneIdeal.isRegularScheme_of_isBlowup_mul_idealJ`, `Singularity.DFourOneIdeal.isRegularScheme_blowup_idealQ`, `Singularity.DFourOneIdeal.exists_ringEquiv_idealChart_X₁`, `Singularity.DFourOneIdeal.exists_ringEquiv_idealChart_z₁`, `Singularity.DFourOneIdeal.exists_ringEquiv_idealChart_s`, `Singularity.DFourOneIdeal.exists_ringEquiv_idealChart_z`, `Singularity.DFourOneIdeal.exists_isOpenChart_s`, `Singularity.DFourOneIdeal.exists_isOpenChartAt_of_isBlowup_mul_idealJ`, `Singularity.boundaryComponents_eq_image_closure`, `Singularity.DFourOneIdeal.etaE`, `Singularity.DFourOneIdeal.etaF`, `Singularity.DFourOneIdeal.primeE`, `Singularity.DFourOneIdeal.primeF`, `Singularity.DFourOneIdeal.isPrimeDivisorPoint_etaE`, `Singularity.DFourOneIdeal.isPrimeDivisorPoint_etaF`, `Singularity.DFourOneIdeal.not_etaE_specializes_etaF`, `Singularity.DFourOneIdeal.not_etaF_specializes_etaE`, `Singularity.DFourOneIdeal.not_etaF_specializes_etaF`, `Singularity.DFourOneIdeal.isInvertibleIdealSheaf_comap_maxIdeal` | partial |
| Proposition 3.1.4 | SG0V100304 | `frobenius`, `Singularity.Algebra.injective_frobenius_iff_isReduced`, `PerfectRing.toPerfectField`, `PerfectField.toPerfectRing`, `Algebra.IsAlgebraic.isSeparable_of_perfectField`, `perfectField_iff_isSeparable_algebraicClosure`, `X_pow_sub_C_irreducible_of_prime`, `perfectClosure.perfectRing`, `perfectClosure.isPurelyInseparable`, `PerfectRing.liftEquiv`, `IsPurelyInseparable.minpoly_eq'`, `IsPurelyInseparable.algebraMap_elemReduct_eq'`, `IsPurelyInseparable.elemExponent_le_of_pow_mem'`, `IsPurelyInseparable.finrank_eq_pow`, `Singularity.finrank_eq_pow_card_of_minimal` | proved |
| Theorem 3.2.3 | SG0V100307 | `Singularity.IsPIndependentSet.exists_isPBasisSet_superset`, `Singularity.exists_isPBasisSet`, `Singularity.IsPBasisSet.cardinalMk_eq`, `Singularity.IsPIndependent.linearIndependent_iterateFrobenius`, `Singularity.IsPBasisSet.exists_mem_span_pMonomial`, `Singularity.IsPBasisSet.adjoin_iterateFrobenius_eq_top`, `Singularity.finrank_frobenius_range_eq` | proved |
| Theorem 3.2.4 | SG0V100308 | `Singularity.isPBasisSet_union_of_algebraicIndependent`, `Singularity.pDegree_eq_card_add_of_algebraicIndependent`, `Singularity.pDegree_eq_of_finite`, `Singularity.rank_frobenius_eq_of_finite`, `Singularity.pDegree_eq_trdeg_add`, `Singularity.pDegree_eq_ringKrullDim_add`, `Singularity.pDegree_le_of_isAlgebraic` | proved |
| Proposition 3.2.5 | SG0V100309 | `Singularity.isPBasis_iff_isTranscendenceBasis_and_isSeparable` | proved |
| Lemma 3.2.6 | SG0V10030A | `Singularity.preservesPIndep_iff_isTranscendentalSeparable`, `Singularity.Algebra.pSubring_eq_top_of_isSeparable`, `Singularity.IsPBasisSet.image_of_isSeparable`, `Singularity.pDegree_eq_of_isSeparable` | proved |
| Theorem 3.2.7 | SG0V10030B | `Singularity.isTranscendentalSeparable_iff_isReduced_tensorProduct`, `Singularity.macLane_tfae_set`, `Singularity.exists_isPBasisSet_superset_image` | proved |
| Corollary 3.2.10 | SG0V10030C | `Singularity.preservesPIndep_of_algebraicIndependent` | proved |
| Lemma 3.2.11 | SG0V10030D | `Singularity.IsPBasisSet.existsUnique_lift` | proved |
| Theorem 3.3.4 | SG0V10030H | `Singularity.IsPBasisSet.existsUnique_derivation`, `Singularity.IsPBasisSet.derivationEquiv`, `Singularity.IsPBasisSet.kaehlerBasis`, `Singularity.pDegree_eq_toENat_rank_kaehlerDifferential`, `Singularity.isPIndependentSet_iff_linearIndependent_kaehlerD`, `Singularity.isPBasisSet_iff_kaehlerD`, `Singularity.isTranscendentalSeparable_iff_injective_mapBaseChange`, `Singularity.kaehlerDifferentialQuotientEquiv` | proved |
| Theorem 3.3.5 | SG0V10030J | `Singularity.IsRingPBasis.existsUnique_ringHom_mvPowerSeries` | proved |
| Theorem 3.3.6 | SG0V10030K | `Singularity.IsRingPBasis.rank_absoluteJacobianMatrix_map_le_height`, `Singularity.IsRingPBasis.isRegularLocalRing_quotient_iff_rank_absoluteJacobianMatrix_map_eq_height`, `Singularity.IsRingPBasis.fittingIdeal_kaehlerDifferential`, `Singularity.IsRingPBasis.zeroLocus_fittingIdeal_kaehlerDifferential` | proved |
| Proposition 3.3.7 | SG0V10030M | `Singularity.IsRingPBasis.fittingIdeal_kaehlerDifferential_baseChange_of_separable`, `Singularity.IsRingPBasis.absoluteJacobianIdeal_baseChange_of_separable`, `Singularity.IsRingPBasis.compl_regularLocus_baseChange_of_separable` | proved |
| Proposition 3.4.2 | SG0V10030P | `Singularity.IsFFinite.quotient`, `Singularity.IsFFinite.localization`, `Singularity.IsFFinite.of_finiteType`, `Singularity.IsFFinite.of_finite`, `Singularity.IsFFinite.adicCompletion_maximalIdeal` | proved |
| Theorem 3.4.3 | SG0000000N | `Singularity.Algebra.isRegularLocalRing_iff_flat_frobenius` | proved |
| Theorem 3.4.4 | SG0V10030Q | `Singularity.isRingPBasis_sumElim_of_isFFinite` | proved |
| Theorem 3.4.5 | SG0V10030R | `Singularity.Algebra.KunzExcellence` | stated |
| Theorem 3.5.2 | SG0000000P | `Singularity.cohen_structure` | proved |
| Theorem 3.5.3 | SG0V10030T | `Singularity.IsPBasisSet.existsUnique_isCoefficientField`, `Singularity.IsPBasisSet.coefficientFieldEquiv`, `Singularity.Algebra.exists_ringHom_residue_section_of_perfectRing`, `Singularity.Algebra.IsCoefficientField.eq`, `Singularity.Algebra.exists_ringEquiv_coefficientField_change` | proved |
| Proposition 3.5.4 | SG0V10030V | `Singularity.Algebra.isDiscreteValuationRing_groundLocalRing`, `Singularity.Algebra.maximalIdeal_groundLocalRing`, `Singularity.Algebra.residueFieldGroundEquiv_residue_X`, `Singularity.Algebra.residueFieldGroundEquiv_residue_C`, `Singularity.Algebra.not_forall_mem_coefficientField_groundCompletion` | proved |
| Theorem 3.6.2 | SG0V10030X | `Singularity.exists_natCast_of_artinSchreier`, `Singularity.artinSchreierPoly_irreducible_or_splits`, `Singularity.finrank_adjoin_artinSchreier`, `Singularity.isGalois_adjoin_artinSchreier`, `Singularity.exists_adjoin_artinSchreier_generator`, `Singularity.exists_artinSchreier_of_finrank_eq`, `Singularity.adjoin_artinSchreier_eq_iff` | proved |
| Proposition 3.6.3 | SG0V10030Y | `Singularity.adjoin_eq_top_of_purelyInseparable`, `Singularity.adjoin_pthRoot_eq_iff` | proved |
| Proposition 3.6.4 | SG0V10030Z | `Singularity.finrank_adjoin_artinSchreier_of_valuation`, `Singularity.valuation_artinSchreier_root`, `Singularity.exists_valuation_eq_of_mem_adjoin_artinSchreier`, `Singularity.exists_valuation_eq_inv_of_adjoin_artinSchreier`, `Singularity.exists_valuation_sub_lt_one_of_mem_adjoin_artinSchreier`, `Singularity.exists_artinSchreier_reduction` | proved |
| Proposition 4.1.4 | SG0V100404 | `Singularity.Monomialization.ringKrullDim_eq_valuationRank` | proved |
| Theorem 4.1.5 | SG0V100405 | `Singularity.Monomialization.chevalley_extension` | proved |
| Theorem 4.2.3 | SG0V100408 | `Singularity.Monomialization.subsingleton_isCenter_of_isSeparated`, `Singularity.Monomialization.existsUnique_isCenter_of_isProper_spec` | proved |
| Proposition 4.2.4 | SG0V100409 | `Singularity.Monomialization.existsUnique_isCenter_and_map_eq`, `Singularity.Monomialization.existsUnique_isCenter_blowup`, `Singularity.Monomialization.mem_blowupSchemeChartOpen_iff`, `Singularity.Monomialization.range_stalk_blowup_eq_centerLocalRing` | proved |
| Proposition 4.2.5 | SG0V10040A | `Singularity.Monomialization.instIsDirectedProperModel`, `Singularity.Monomialization.centerHomeomorph`, `Singularity.Monomialization.ProperModel.scheme`, `Singularity.Monomialization.ProperModel.isIntegral_scheme`, `Singularity.Monomialization.ProperModel.isProper_toSpec`, `Singularity.Monomialization.ProperModel.functionFieldEquiv`, `Singularity.Monomialization.ProperModel.dominates_iff_eq_center`, `Singularity.Monomialization.ProperModel.modelPointHomeomorph`, `Singularity.Monomialization.ProperModel.existsUnique_isCenter`, `Singularity.Monomialization.exists_properModel_of_isProper`, `Singularity.Monomialization.ProperModel.map`, `Singularity.Monomialization.schemeLimit`, `Singularity.Monomialization.schemeCenterHomeomorph`, `Singularity.Monomialization.ProperModel.le_iff_exists_isKMorphism`, `Singularity.Monomialization.ProperModel.IsKMorphism.eq_map`, `Singularity.Monomialization.exists_iso_properModel`, `Singularity.Monomialization.ProperModel.genericMap_schemeHom`, `Singularity.Monomialization.ProperModel.isKMap_schemeHom` | partial |
| Theorem 4.2.6 | SG0000000X | `Singularity.ZariskiRiemann.compactSpace` | proved |
| Theorem 4.3.2 | SG0V10040C | `Singularity.Monomialization.valuationRationalRank_add_valuationResidueTrdeg_le`, `Singularity.Monomialization.IsAbhyankarValuation.exists_basis_valueGroup`, `Singularity.Monomialization.IsAbhyankarValuation.fg_residueField`, `Singularity.Monomialization.exists_valuationRationalRank_add_trdeg_le_ringKrullDim`, `Singularity.Monomialization.AbhyankarLocalEquality`, `Singularity.Monomialization.abhyankarInequality_local`, `Singularity.Monomialization.abhyankarInequality_functionField` | partial |
| Theorem 4.3.3 | SG0V10040D | `Singularity.localUniformization_abhyankar` | stated |
| Theorem 4.4.3 | SG0V10040F | `Singularity.Monomialization.finite_setOf_isExtension`, `Singularity.Monomialization.sum_ramificationIndex_mul_inertiaDegree_le_finrank`, `Singularity.Monomialization.sum_ramificationIndex_mul_inertiaDegree_eq_finrank`, `Singularity.Monomialization.sum_ramificationIndex_mul_inertiaDegree_eq_finrank_of_isSeparable` | proved |
| Theorem 4.4.4 | SG0V10040G | `Singularity.Monomialization.exists_defect_eq_pow_of_isHenselian` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 4.4.5 | SG0V10040H | `Singularity.Monomialization.defect_mul` | proved |
| Lemma 4.4.7 | SG0V10040P | `Singularity.Monomialization.exists_basis_valuation_sum_eq` | proved |
| Corollary 4.4.8 | SG0V10040J | `Singularity.Monomialization.exists_forall_valuation_sub_le_of_isDefectlessExtension` | proved |
| Theorem 4.5.3 | SG0V10040M | `Singularity.Monomialization.RamificationTheory` | stated |
| Corollary 4.5.4 | SG0V10040N | `Singularity.Monomialization.IsTame.finrank_eq` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 4.5.5 | SG0V10040G | `Singularity.Monomialization.exists_defect_eq_pow_of_isHenselian` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 4.6.4 | SG0V10040V | `Singularity.Monomialization.exists_isPseudoCauchy_isPseudoLimit`, `Singularity.Monomialization.exists_ratFunc_isPseudoLimit` | proved |
| Corollary 4.6.5 | SG0V10040W | `Singularity.Monomialization.exists_isMaximalImmediateExtension` | proved |
| Proposition 4.6.7 | SG0V10040X | `Singularity.Monomialization.IsAlgebraicallyMaximal.isHenselian`, `Singularity.Monomialization.IsDefectless.isAlgebraicallyMaximal` | proved |
| Theorem 4.7.3 | SG0V100410 | `Singularity.Monomialization.IsArtinSchreierDefectExtension.tfae`, `Singularity.Monomialization.isDependentDefectExtension_of_pow_mem` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 4.7.4 | SG0V100411 | `Singularity.Monomialization.IsArtinSchreierDefectExtension.isIndependentDefectExtension_of_perfectRing`, `Singularity.Monomialization.IsArtinSchreierDefectExtension.distanceCut_eq_Iio_of_perfectRing` | proved |
| Proposition 4.7.5 | SG0V100412 | `Singularity.Monomialization.exists_e3` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 5.1.3 | SG0V100503 | `Set.IsWF.add`, `Set.AddAntidiagonal.finite_of_isWF`, `Set.IsPWO.addSubmonoid_closure`, `Singularity.Neumann.finite_setOf_sum_eq` | proved |
| Theorem 5.1.4 | SG0V100504 | `Singularity.HahnField.addVal_single`, `Singularity.HahnField.residueEquiv`, `Singularity.HahnField.residueEquiv_symm_residue`, `Singularity.HahnField.leadingCoeffHom`, `Singularity.HahnField.leadingCoeffHom_apply` | proved |
| Theorem 5.1.5 | SG0V100505 | `Singularity.HahnField.isMaximallyComplete_addVal`, `Singularity.Charts.exists_limit_absValSubgroup` | proved |
| Theorem 5.1.6 | SG0V100506 | `Singularity.HahnField.isAlgClosed`, `Singularity.HahnField.perfectField` | proved |
| Theorem 5.2.4 | SG0V10050A | `Singularity.Monomialization.KaplanskyUniqueness`, `Singularity.Monomialization.kaplanskyUniqueness` | proved |
| Theorem 5.2.5 | SG0V10050B | `Singularity.Charts.exists_algHom_absVal_eq` | proved |
| Theorem 5.2.6 | SG0V10050C | `Singularity.Charts.isGaussTuple_single` | proved |
| Theorem 5.3.3 | SG0V10050F | `Singularity.Monomialization.card_roots_filter_le` | proved |
| Theorem 5.3.4 | SG0V10050G | `Singularity.T1CompleteCase.mem_adjoin_of_valuation_sub_lt` | proved |
| Theorem 5.3.5 | SG0V10050H | `Singularity.Monomialization.rel_roots_of_gaussNorm_sub_le` | proved |
| Theorem 5.3.6 | SG0V10050J | `Singularity.Monomialization.frobeniusBarycentre_estimate`, `Singularity.Monomialization.exists_frobeniusBarycentre` | proved |
| Theorem 5.3.7 | SG0V10050K | `Singularity.Charts.distance_perfectClosure_le` | proved |
| Theorem 5.4.2 | SG0V10050N | `Singularity.isAdditivePoly_iff_isPPolynomial`, `Singularity.prod_X_sub_C_mem_lifts` | proved |
| Theorem 5.4.4 | SG0V10050Q | `Singularity.IsPPolynomial.image_closedDisc` | proved |
| Theorem 5.4.5 | SG0V10050R | `Singularity.AdditiveSeries.ConvergesOn.image_closedDisc` | proved |
| Theorem 6.1.3 | SG0V100602 | `Singularity.exists_isUniversalBlowup_of_isFiniteTypeIdeal`, `Singularity.IsUniversalBlowup.pullback_snd` | proved |
| Proposition 6.1.4 | SG0V100603 | `Singularity.IsUniversalBlowup.isLocallyProjective`, `Singularity.IsUniversalBlowup.isProper`, `Singularity.IsUniversalBlowup.isIso_restrict_supportCompl`, `Singularity.IsUniversalBlowup.dense_preimage`, `Singularity.IsUniversalBlowup.isReduced`, `Singularity.IsUniversalBlowup.isIntegral`, `Singularity.IsUniversalBlowup.birationalOver` | proved |
| Proposition 6.1.5 | SG0V100604 | `Singularity.map_idealChart_eq_span`, `Singularity.algebraMap_mem_nonZeroDivisors_idealChart`, `Singularity.idealChartPresentation_surjective`, `Singularity.idealChartPresentation_eq_zero_iff` | proved |
| Proposition 6.1.6 | SG0V100605 | `Singularity.IsUniversalBlowup.comp`, `Singularity.IsUniversalBlowup.exists_iso_comp`, `Singularity.IsUniversalBlowup.mul_left`, `Singularity.IsUniversalBlowup.pow` | proved |
| Proposition 6.1.7 | SG0V100606 | `Singularity.IsBlowup.exists_comap_compositeIdeal_eq`, `Singularity.IsBlowup.exists_isBlowup_comp`, `Singularity.map_compositeIdeal_ideal_of_isIso` | proved |
| Corollary 6.1.8 | SG0V100607 | `Singularity.IsBlowupSequenceIn.exists_isBlowup` | proved |
| Proposition 6.1.9 | SG0V100608 | `Singularity.ProjectiveBirationalIsBlowup` | stated |
| Theorem 6.2.4 | SG0V10060C | `Singularity.exists_isNormalization_of_locallyOfFiniteType`, `Singularity.LocallyUniversallyFiniteNormalization`, `Singularity.LocallyUniversallyFiniteNormalization.exists_isNormalization`, `Singularity.LocallyUniversallyFiniteNormalization.exists_isNormalizedBlowup`, `Singularity.exists_isNormalizedBlowup`, `Singularity.FiniteNormalizationOverQuasiExcellent` | partial |
| Proposition 6.2.5 | SG0V10060D | `Singularity.IsNormalizedBlowup.universalProperty`, `Singularity.IsNormalizedBlowup.isNowhereDense_support_comap`, `Singularity.IsNormalizedBlowup.exists_iso_comp`, `Singularity.IsNormalizedBlowup.mul_left` | proved |
| Theorem 6.2.6 | SG0V10060E | `Singularity.isIntegralOverIdeal_iff_forall_valuation` | proved |
| Corollary 6.2.7 | SG0V10060F | `Singularity.isIntegralOverIdeal_stalkIdeal_iff_of_dominatingDVR`, `Singularity.IsNormalizedBlowup.exists_iso_of_dominatingDVR`, `Singularity.isIntegralOverIdeal_stalkIdeal_pow_iff_of_dominatingDVR` | proved |
| Theorem 6.2.8 | SG0V10060G | `Singularity.IsNormalizedBlowup.isIntegralOverIdeal_ideal_pow_iff` | partial |
| Proposition 6.2.9 | SG0V10060H | `Singularity.LocallyUniversallyFiniteNormalization`, `Singularity.IsNormalizedBlowup.exists_isBlowup_integralClosurePowSheaf`, `Singularity.exists_integralClosurePow_succ_eq_of_isNowhereDense`, `Singularity.pullbackIdealAt_integralClosurePowSheaf`, `Singularity.Algebra.normalizedChart_eq_integralClosure`, `Singularity.Algebra.isIntegrallyClosed_normalizedChart`, `Singularity.Algebra.normalizedChart_eq_idealChart`, `Singularity.Algebra.isIntegrallyClosed_idealChart`, `Singularity.IsNormalizedBlowup.exists_isBlowup_integralClosurePowSheaf_of_isQuasiExcellent`, `Singularity.FiniteNormalizationOverQuasiExcellent` | partial |
| Proposition 6.2.10 | SG0V10060J | `Singularity.IsNormalizedBlowup.exists_isNormalizedBlowup_comp`, `Singularity.compositeIdeal`, `Singularity.IsNormalizedBlowup.map_compositeIdeal_ideal`, `Singularity.normalizedBlowupComposition`, `Singularity.support_compositeIdeal_subset`, `Singularity.IsNormalizedBlowup.comp_of_comap_eq`, `Singularity.IsNormalizedBlowup.of_comap_eq`, `Singularity.IsNormalizedBlowup.exists_map_stalkIdeal_eq_pow_mul`, `Singularity.IsNormalizedBlowup.exists_isNormalizedBlowup_comp_of_isQuasiExcellent`, `Singularity.FiniteNormalizationOverQuasiExcellent`, `Singularity.IsNormalizedBlowup.isIso_c` | partial |
| Proposition 6.2.11 | SG0V10060K | `Singularity.isBlowup_spec_subalgebra`, `Singularity.isBlowup_spec_integralClosure`, `Singularity.isInteger_smul_of_mem_comap_span`, `Singularity.isDomain_and_isIntegrallyClosed_localization_iff`, `Singularity.IsNormalization.exists_isBlowup` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 6.3.4 | SG0V10060P | `Singularity.exists_logChart_free_of_span_eq_maximalIdeal`, `Singularity.LogChart.isRegularLocalRing_of_free`, `Singularity.LogChart.span_freeMono_sup_eq_maximalIdeal`, `Singularity.LogChart.radical_eq_span_prod_freeMono`, `Singularity.exists_logChart_free_iff` | proved |
| Theorem 6.3.5 | SG0V10060Q | `Singularity.KatoLogRegularNormal`, `Singularity.KatoLogRegularLocusOpen` | stated |
| Proposition 6.3.6 | SG0V10060R | `Singularity.OneBlowup.isMonomialIn_of_le_radical` | proved |
| Proposition 6.3.7 | SG0V10060S | `Singularity.stratumChartMap`, `Singularity.range_stratumChartMap`, `Singularity.ker_stratumChartMap`, `Singularity.ker_stratumChartMap_of_span_eq_maximalIdeal`, `Singularity.algebraMap_prod_pow_eq_idealChart`, `Singularity.Algebra.isRegularLocalRing_quotient_span_range`, `Singularity.ker_stratumChartAeval`, `Singularity.range_stratumChartAeval`, `Singularity.stratumChartQuotientEquiv`, `Singularity.isRegularRing_idealChart_stratum`, `Singularity.stratumChartKill`, `Singularity.ker_stratumChartKill`, `Singularity.eraseVarsQuotient`, `Singularity.isPrime_map_ker_and_notMem`, `Singularity.ringKrullDim_quotient_add_card`, `Singularity.IsRegularSystemOfParameters.radical_span_prod_of_subset`, `Singularity.IsRegularSystemOfParameters.exists_union_of_isRegularLocalRing_quotient` | partial |
| Proposition 6.4.4 | SG0V10060X | `Singularity.Toric.fg_monoid`, `Singularity.Toric.nsmul_mem_monoid_iff`, `Singularity.Toric.closure_monoid_eq_top`, `Singularity.Toric.exists_mem_interior_dual`, `Singularity.Toric.torusEquiv`, `Singularity.Toric.isLocalization_faceHom_bot`, `Singularity.Toric.isLocalization_faceHom`, `Singularity.Toric.IsFace.isLatticeFace`, `Singularity.Toric.isDomain_toricRing`, `Singularity.Toric.isNoetherianRing_toricRing`, `Singularity.Toric.isIntegrallyClosed_monoid`, `Singularity.Toric.isNoetherianRing_monoid`, `Singularity.Toric.isIntegrallyClosed_toricRing`, `Singularity.Toric.ringKrullDim_toricRing`, `Singularity.Toric.regularMonoidEquiv`, `Singularity.Toric.regularAlgEquiv`, `Singularity.Toric.IsRegular.isRegularRing_toricRing`, `Singularity.Toric.IsRegular.isRegularScheme_toricScheme`, `Singularity.Toric.isRegular_of_isRegularRing`, `Singularity.Toric.isRegularRing_toricRing_iff`, `Singularity.Toric.isRegularScheme_toricScheme_iff`, `Singularity.Toric.orbitIdeal`, `Singularity.Toric.orbitQuotientEquiv`, `Singularity.Toric.map_faceHom_orbitIdeal`, `Singularity.Toric.exists_orbitCone`, `Singularity.Fan.orbitIdealSheaf`, `Singularity.Fan.idealSheaf`, `Singularity.Fan.comap_ι_orbitIdealSheaf`, `Singularity.Fan.exists_orbitCone`, `Singularity.Fan.toricVariety`, `Singularity.Fan.regularLocus_eq_iSup`, `Singularity.Fan.exists_isRegular_of_mem_regularLocus`, `Singularity.Toric.isRegular_of_isRegularLocalRing_of_orbitIdeal_le`, `Singularity.Toric.exists_regular_coordinates`, `Singularity.Fan.exists_logChart_boundary`, `Singularity.Fan.mem_regularLocus_iff_isRegular`, `Singularity.Fan.exists_orbitCone_isRegular_iff`, `Singularity.Fan.exists_logChart_boundary_orbitCone`, `Singularity.Toric.exists_logChart_localization` | partial |
| Theorem 6.4.5 | SG0V10060Y | `Singularity.starSubdivisionIsFan`, `Singularity.Toric.exists_mem_le_of_subdivides`, `Singularity.Fan.subdivisionMorphism`, `Singularity.Toric.setOf_starSubdivision_le_of_notMem`, `Singularity.Toric.setOf_starSubdivision_le_of_mem`, `Singularity.Toric.exists_starHeight_eq_dotProduct`, `Singularity.Fan.isProper_subdivisionMorphism`, `Singularity.Fan.preimage_opensRange_ι_eq_iSup`, `Singularity.Fan.birational_subdivisionMorphism`, `Singularity.Fan.isIso_morphismRestrict`, `Singularity.Fan.preimage_torus` | partial |
| Proposition 6.4.6 | SG0V10060Z | `Singularity.Toric.mem_newtonPolyhedron_iff`, `Singularity.Toric.mem_integralClosure_monomialIdeal_iff`, `Singularity.Toric.isFan_normalFan`, `Singularity.Toric.subdivides_normalFan`, `Singularity.Toric.IsRationalPolyhedral.inf_dual_cone`, `Singularity.Toric.IsRationalPolyhedral.dual`, `Singularity.Toric.mem_monoid_normalCone_iff`, `Singularity.Toric.mem_monoid_normalCone_iff_exists_isNewtonPoint`, `Singularity.Toric.integralClosurePow_monomialIdeal_eq_pow`, `Singularity.Toric.normalizedChartEquivMonoidAlgebra`, `Singularity.Toric.integralClosureEquivMonoidAlgebra`, `Singularity.Toric.idealChartEquivMonoidAlgebra`, `Singularity.Toric.blowupMonomialIdealIso`, `Singularity.Toric.blowupMonomialIdealIso_hom_toricMorphism`, `Singularity.Toric.monomialIdealFan`, `Singularity.Toric.planeBlowupIso`, `Singularity.Toric.planeBlowupIso_hom_toricMorphism`, `Singularity.Toric.isNormalizedBlowup_toricMorphism_monomialIdeal`, `Singularity.Toric.isNormalization_specMap_normalizedChartHom` | partial |
| Theorem 6.5.3 | SG0V100612 | `Singularity.RegularSubdivisionExists`, `Singularity.regularSubdivisionExists` | proved |
| Corollary 6.5.4 | SG0V100613 | `Singularity.Toric.supportIdeal`, `Singularity.Toric.map_faceHom_supportIdeal`, `Singularity.Toric.exists_supportIdeal`, `Singularity.Toric.supportIdeal_starHeight_eq_top`, `Singularity.Fan.toricVariety`, `Singularity.Fan.opensRange_ι_inf`, `Singularity.Fan.subdivisionMorphism`, `Singularity.Fan.isRegularScheme_toricVariety_iff`, `Singularity.Fan.isIso_morphismRestrict`, `Singularity.Fan.preimage_opensRange_ι`, `Singularity.Fan.preimage_torus`, `Singularity.Fan.isProper_subdivisionMorphism`, `Singularity.Fan.isProper_subdivisionMorphism_of_subdivides`, `Singularity.Fan.valuativeCriterion_existence`, `Singularity.Fan.isSeparated`, `Singularity.Fan.valuativeCriterion_uniqueness`, `Singularity.Fan.isIso_morphismRestrict_regular`, `Singularity.Fan.isIso_morphismRestrict_regularLocus`, `Singularity.Fan.exists_isBlowup_of_isNormalizedBlowup`, `Singularity.IsBlowupSequenceIn.comp_isNormalizedBlowup`, `Singularity.image_subset_compl_regularLocus`, `Singularity.Fan.isNowhereDense_support`, `Singularity.Fan.subdivision_trans`, `Singularity.Fan.subdivision_zero`, `Singularity.Fan.subdivisionMorphism_comp`, `Singularity.Fan.isRegular_bot`, `Singularity.isNormalizedBlowup_of_iSup_eq_top`, `Singularity.Fan.exists_supportIdealSheaf`, `Singularity.Fan.idealSheaf`, `Singularity.Fan.regularSubdivision_resolution`, `Singularity.Fan.preimage_torus_eq`, `Singularity.Fan.exists_supportIdealSheaf_normalFan`, `Singularity.Toric.exists_normalFan_supportIdeal`, `Singularity.Fan.exists_isBlowup_of_starSubdivisions`, `Singularity.Fan.isLocallyProjective_of_starSubdivisions`, `Singularity.Fan.StarSubdivisionIsNormalizedBlowup`, `Singularity.Fan.starSequence_resolution`, `Singularity.Fan.exists_fans_of_isStarSequence` | partial |
| Theorem 6.5.5 | SG0V100614 | `Singularity.PerronZariskiBases`, `Singularity.perronZariskiBases` | proved |
| Theorem 6.5.6 | SG0V100615 | `Singularity.LogRegularResolution` | stated |
| Theorem 6.5.7 | SG0V100616 | `Singularity.UnimodularTriangulationOfMultiple` | stated |
| Proposition 7.1.3 | SG0V100702 | `Singularity.AnPoint.bijective_toSeminorm` | proved |
| Proposition 7.1.4 | SG0V100703 | `Singularity.AnPoint.exists_isEquiv_valuation_of_isTrivialOn` | proved |
| Proposition 7.1.5 | SG0V100704 | `Singularity.AnPoint.exists_isExtension_iff_isCentre` | proved |
| Proposition 7.1.6 | SG0V100705 | `Singularity.BethPoint.exists_idealNorm_eq` | proved |
| Theorem 7.2.3 | SG0V100708 | `Singularity.mem_monomialIdeal_iff_coeff`, `Singularity.exists_monomialOrder_eq`, `Singularity.mem_monomialIdeal_localization_iff_coeff`, `Singularity.exists_monomialOrder_eq_localization`, `Singularity.monomialAbsoluteValue_dominates`, `Singularity.setOf_neg_log_monomialAbsoluteValue_eq_closure`, `Singularity.span_rat_setOf_neg_log_monomialAbsoluteValue`, `Singularity.isTranscendenceBasis_weightLatticeResidue`, `Singularity.ringKrullDim_localization_weightPrime` | proved |
| Theorem 7.2.4 | SG0V100709 | `Singularity.gaussNorm_mul_of_isGaussRestricted` | proved |
| Proposition 7.2.5 | SG0V10070A | `Singularity.apply_le_monomialNorm`, `Singularity.monomialNorm_algebraMap` | proved |
| Proposition 7.2.6 | SG0V10070B | `Singularity.apply_eq_monomialNorm_of_linearIndependent`, `Singularity.eq_of_linearIndependent`, `Singularity.weightPrime_eq_maximalIdeal_of_linearIndependent`, `Singularity.apply_lt_one_iff_of_linearIndependent` | proved |
| Proposition 7.3.4 | SG0V10070F | `Singularity.BethPoint.topology_eq_induced` | proved |
| Theorem 7.3.5 | SG0V10070G | `Singularity.LinkPoint.comapHomeomorph` | proved |
| Proposition 7.3.6 | SG0V10070H | `Singularity.IsPair.range_centre` | proved |
| Theorem 7.3.7 | SG0V10070J | `Singularity.LinkPoint.eq_of_idealNorm_eq` | proved |
| Proposition 7.3.8 | SG0V10070K | `Singularity.LinkPoint.isOpen_setOf_liesOver_centre_mem` | proved |
| Theorem 7.4.1 | SG0V10070M | `Singularity.BethPoint.compactSpace` | proved |
| Lemma 7.4.2 | SG0V10070N | `Singularity.isClosed_range_coe_boundedSeminorm`, `Singularity.isCompact_range_coe_boundedSeminorm`, `Singularity.isClosed_affineNormalizedLink`, `Singularity.isCompact_affineNormalizedLink`, `Singularity.t2Space_affineNormalizedLink`, `Singularity.BethPoint.isEmbedding_sectionValue_top`, `Singularity.BethPoint.range_sectionValue_top`, `Singularity.LinkPoint.isEmbedding_sectionValue_top`, `Singularity.LinkPoint.range_sectionValue_top` | proved |
| Corollary 7.4.3 | SG0V10070P | `Singularity.LinkPoint.isInducing_idealNorm_support_le` | proved |
| Corollary 7.4.5 | SG0V10070R | `Singularity.LinkPoint.exists_finite_cover` | proved |
| Theorem 7.5.3 | SG0V10070V | `Singularity.LinkPoint.exists_isMonomialAt_of_isStratumPoint`, `Singularity.LinkPoint.exists_isClosedEmbedding_stratumSimplex`, `Singularity.LinkPoint.eq_of_isMonomialAt_of_isStratumPoint`, `Singularity.LinkPoint.existsUnique_of_mem_skeleton`, `Singularity.LinkPoint.isClosed_skeleton`, `Singularity.LinkPoint.IsRetraction.eq_of_mem_skeleton`, `Singularity.LinkPoint.continuous_of_isRetraction`, `Singularity.LinkPoint.IsRetraction.exists_specializes_le`, `Singularity.LinkPoint.IsRetraction.eq_of_linearIndependent` | proved |
| Proposition 7.5.4 | SG0V10070W | `Singularity.toricLink`, `Singularity.ToricLink`, `Singularity.ToricResolution`, `Singularity.Fan.toricVariety`, `Singularity.Fan.toricMorphism`, `Singularity.sncLinkTheorem`, `Singularity.Fan.isModel_toricMorphism`, `Singularity.Fan.isIso_restrict_toricMorphism`, `Singularity.Fan.isProper_toricMorphism`, `Singularity.Fan.isSncPair_comap_toricBoundary` | partial |
| Theorem 7.5.5 | SG0V10070X | `Singularity.SncLinkDeformationRetract` | stated |
| Theorem 7.6.3 | SG0V100710 | `Singularity.IsPair.link_of_isBlowup`, `Singularity.IsPair.link_of_isNormalizedBlowup` | proved |
| Proposition 7.6.4 | SG0V100711 | `Singularity.LinkPoint.range_reduction` | proved |
| Proposition 7.6.5 | SG0V100712 | `Singularity.StratumBlowupSubdivides` | stated |
| Proposition 7.6.6 | SG0V100713 | `Singularity.IsPair.exists_iso_of_idealNorm_eq` | proved |
| Lemma 8.1.2 | SG0V100801 | `Singularity.exists_forall_isRegularSystemOfParameters_of_eq_span_prod`, `Singularity.exists_forall_isRegularSystemOfParameters_of_isSncAt`, `Singularity.exists_isOpen_forall_isSncAt`, `Singularity.exists_isOpen_isSncDivisor_of_eq_span_prod`, `Singularity.isOpen_setOf_isSncAt`, `Singularity.isSncDivisor_comap_ι`, `Singularity.exists_isOpen_isRegularScheme_subscheme`, `Singularity.isRegularScheme_subscheme_of_isSncDivisor`, `Singularity.existsUnique_span_prod_pow_of_isSncAt` | partial |
| Proposition 8.1.4 | SG0V100805 | `Singularity.IsBlowup.isLocallyProjective`, `Singularity.IsStrongResolutionOfPair.consequences`, `Singularity.IsStrongResolutionOfPair.birationalOver` | proved |
| Corollary 8.1.6 | SG0V100806 | `Singularity.OneBlowupInDim.exists_resolution` | proved |
| Corollary 8.1.7 | SG0V100807 | `Singularity.OneBlowupInDim.exists_monomialPrincipalization` | proved |
| Proposition 8.1.10 | SG0V100808 | `Singularity.NormalOneBlowupInDim.oneBlowupInDim` | proved |
| Proposition 8.2.2 | SG0V10080A | `Singularity.trivialFrame_pair` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 8.2.4 | SG0V10080B | `Singularity.IsBoundaryPair.blowup`, `Singularity.IsBlowup.isRegularScheme_iff`, `Singularity.IsBoundaryPair.exists_linkPoint_centre` | proved |
| Lemma 8.4.4 | SG0V10080K | `Singularity.LinkFrame.torusValuation_gauss` | proved |
| Lemma 8.4.5 | SG0V10080M | `Singularity.LinkFrame.levelFibre_eq_singleton` | proved |
| Lemma 8.4.7 | SG0V10080Q | `Singularity.LinkFrame.exists_isStable_stalkIso_chartRing`, `Singularity.LinkFrame.exists_isStable_controlsAt_chartRing` | proved |
| Proposition 8.4.8 | SG0V10080R | `Singularity.LinkFrame.exists_controlsAt_of_hasLM`, `Singularity.LinkFrame.chartNearFibreAt_of_hasLM` | proved |
| Theorem 8.5.1 | SG0V10080N | `Singularity.ReductionFFiniteInDim`, `Singularity.oneBlowup_of_propertyRAt` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 8.5.2 | SG0V10080P | `Singularity.oneBlowup_of_statements`, `Singularity.exists_isStrongResolution_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 9.1.2 | SG0V100902 | `Singularity.isOpen_logRegularLocus`, `Singularity.KatoChartNear`, `Singularity.KatoLogRefinement` | partial |
| Theorem 9.1.4 | SG0V100904 | `Singularity.existsUnique_isLogTaylorMap_stalk` | proved |
| Lemma 9.1.5 | SG0V100905 | `Singularity.taylorCoeffIdeal_eq_span_generators` | proved |
| Lemma 9.1.6 | SG0V100906 | `Singularity.exists_substAlgHom_comp_eq_of_isLogTaylorMap`, `Singularity.taylorCoeffIdeal_eq_of_isLogTaylorMap`, `Singularity.exists_coeff_taylor_coeff_eq`, `Singularity.taylorCoeffIdeal_taylorCoeffIdeal`, `Singularity.eq_span_mono_of_taylorCoeffIdeal_le`, `Singularity.taylorCoeffIdeal_eq_span_mono`, `Singularity.hasLogLifting_stalk` | proved |
| Lemma 9.1.8 | SG0V100907 | `Singularity.LogChart.exists_eq_unit_mul_mono`, `Singularity.LogChart.eq_of_unit_mul_mono_eq`, `Singularity.LogChart.exists_isInteriorElement_of_eq_span` | proved |
| Proposition 9.2.2 | SG0V100909 | `Singularity.GaussChoice.gaussBeth_eq` | proved |
| Proposition 9.2.4 | SG0V10090B | `Singularity.GaussPointOnLink.controlsAt_iff_exists` | proved |
| Proposition 9.2.5 | SG0V10090C | `Singularity.GaussPointOnLink.controlsAt_mul_iff` | proved |
| Lemma 9.3.1 | SG0V10090D | `Singularity.controlsAt_of_pullbackIdealAt_eq_span` | proved |
| Proposition 9.3.3 | SG0V10090F | `Singularity.controlsAt_of_isLogRefinement` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 9.3.5 | SG0V10090G | `Singularity.exists_step_taylorIdeal`, `Singularity.exists_isLogRefinement_step` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 9.3.6 | SG0V10090H | `Singularity.taylorCoeffIdeal_map_le_of_finiteType` | proved |
| Proposition 9.3.7 | SG0V10090R | `Singularity.controlsAt_trans_of_finiteType`, `Singularity.taylorValueTransfer`, `Singularity.GaussPointOnLink.point_eq_of_isEquivalentAt` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 9.3.8 | SG0V10090J | `Singularity.exists_commonLogRefinement` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 9.4.2 | SG0V10090M | `Singularity.isOpen_logRegularLocus_comap`, `Singularity.validLocus_eq_setOf_liesOver`, `Singularity.isClosed_validLocus`, `Singularity.validLocus_top_threeLines`, `Singularity.planePoint_zero_mem_validLocus`, `Singularity.planePoint_zero_notMem_interior_validLocus`, `Singularity.not_isOpen_validLocus_top_threeLines` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 9.4.3 | SG0V10090N | `Singularity.isOpen_setOf_liesOver_idealNorm_lt_one` | proved |
| Lemma 9.4.4 | SG0V10090P | `Singularity.setOf_liesOver_centre_mem_subset_interior_visibleSet` | proved |
| Proposition 9.4.5 | SG0V10090Q | `Singularity.GaussPointOnLink.visibleSet_eq_of_idealNorm_eq` | proved |
| Lemma 10.1.3 | SG0V101003 | `Singularity.Patching.PatchingSystem.mt_trans` | proved |
| Lemma 10.1.5 | SG0V101005 | `Singularity.Patching.PatchingSystem.plSubmodule`, `Singularity.Patching.PatchingSystem.max_mem_plSubmodule`, `Singularity.Patching.PatchingSystem.min_mem_plSubmodule`, `Singularity.Patching.PatchingSystem.continuous_of_mem_plSubmodule`, `Singularity.Patching.PatchingSystem.const_mem_plSubmodule`, `Singularity.Patching.PatchingSystem.PLFun.eval_add`, `Singularity.Patching.PatchingSystem.PLFun.eval_smul`, `Singularity.Patching.PatchingSystem.PLFun.eval_negate`, `Singularity.Patching.PatchingSystem.PLFun.eval_sup`, `Singularity.Patching.PatchingSystem.PLFun.eval_inf`, `Singularity.Patching.PatchingSystem.PLFun.eval_const`, `Singularity.Patching.PatchingSystem.visPL_add`, `Singularity.Patching.PatchingSystem.visPL_smul`, `Singularity.Patching.PatchingSystem.visPL_negate`, `Singularity.Patching.PatchingSystem.visPL_sup`, `Singularity.Patching.PatchingSystem.visPL_inf`, `Singularity.Patching.PatchingSystem.val_subset_visPL_const` | proved |
| Theorem 10.2.1 | SG0V10100A | `Singularity.Patching.AbstractPatchingTheorem`, `Singularity.Patching.abstractPatchingTheorem` | proved |
| Corollary 10.2.2 | SG0V10100B | `Singularity.Patching.exists_visible_univ` | proved |
| Proposition 10.2.4 | SG0V10100C | `Singularity.Patching.rankOne_patching` | proved |
| Lemma 10.3.1 | SG0V10100D | `Singularity.Patching.PatchingSystem.exists_bump` | proved |
| Lemma 10.3.2 | SG0V10100E | `Singularity.Patching.PatchingSystem.exists_cutoff` | proved |
| Lemma 10.3.4 | SG0V10100F | `Singularity.Patching.PatchingSystem.exists_collar` | proved |
| Lemma 10.3.5 | SG0V10100G | `Singularity.Patching.PatchingSystem.glue_interior_of` | proved |
| Lemma 10.3.6 | SG0V10100H | `Singularity.Patching.PatchingSystem.slice` | proved |
| Proposition 10.4.2 | SG0V10100K | `Singularity.Patching.PatchingSystem.hypersurfaceJoin_of_sphereFilling` | proved |
| Proposition 10.4.3 | SG0V10100M | `Singularity.Patching.PatchingSystem.sphereFilling_of_pointFilling` | proved |
| Proposition 10.4.4 | SG0V10100N | `Singularity.Patching.PatchingSystem.pointFilling` | proved |
| Proposition 10.4.5 | SG0V10100P | `Singularity.Patching.PatchingSystem.globalModels_of_hypersurfaceJoin` | proved |
| Lemma 11.1.2 | SG0V101102 | `Singularity.LinkFrame.mem_weight_iff_exists_mul`, `Singularity.LinkFrame.mem_span_weights_iff`, `Singularity.LinkFrame.algebraicIndependent_of_mem_weight`, `Singularity.LinkFrame.isTranscendenceBasis_of_mem_weight`, `Singularity.LinkFrame.laurentMap`, `Singularity.LinkFrame.laurentMap_injective`, `Singularity.LinkFrame.range_laurentMap`, `Singularity.LinkFrame.exists_mul_eq_of_mem_weight_of_isTorusStable`, `Singularity.mul_mem_semiInvariant`, `Singularity.inv_mem_semiInvariant`, `Singularity.semiInvariantField`, `Singularity.iSupIndep_semiInvariant`, `Singularity.IsWeightFamily`, `Singularity.LinkFrame.isWeightFamily`, `Singularity.IsWeightFamily.mem_iff_exists_mul`, `Singularity.IsWeightFamily.mem_span_iff`, `Singularity.IsWeightFamily.algebraicIndependent`, `Singularity.IsWeightFamily.isTranscendenceBasis`, `Singularity.IsWeightFamily.trdeg_eq`, `Singularity.LinkFrame.trdeg_eq_trdeg_invariantField_add` | partial |
| Proposition 11.1.5 | SG0V101104 | `Singularity.LinkFrame.IsStable.mul` | proved |
| Lemma 11.1.11 | SG0V10110A | `Singularity.exists_hasseSchmidt_of_pBasis`, `Singularity.isIterative_of_pBasis`, `Singularity.coeff_mem_of_pBasis` | proved |
| Corollary 11.1.12 | SG0V10110B | `Singularity.LinkFrame.HasGlobalR.exists_controls_univ`, `Singularity.LinkFrame.HasGlobalR.exists_isLogRegular` | proved |
| Lemma 11.2.1 | SG0V10110C | `Singularity.lex_induction` | proved |
| Proposition 11.2.3 | SG0V10110E | `Singularity.LinkFrame.CubeFrame.n_eq`, `Singularity.LinkFrame.CubeFrame.j_eq`, `Singularity.LinkFrame.closedJ_le`, `Singularity.LinkFrame.closedN_le`, `Singularity.LinkFrame.topologicalKrullDim_subscheme_eq`, `Singularity.LinkFrame.closedN_add_closedJ_lt`, `Singularity.LinkFrame.mu_lt_of_mem_roundClass`, `Singularity.LinkFrame.mu_lt_of_mem_closureClass` | proved |
| Theorem 11.2.4 | SG0V10110F | `Singularity.GlobalROfPropertyRAtFFiniteInDim`, `Singularity.hasGlobalR_of_hasPropertyRAt` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 11.3.2 | SG0V10110J | `Singularity.GaussPointOnLink`, `Singularity.LinkFrame.CubeFrame.gaussPoint_mem_cubeLink`, `Singularity.LinkFrame.CubeFrame.idealNorm_le_gaussBeth`, `Singularity.LinkFrame.CubeFrame.controlsAt_iff_gaussBeth`, `Singularity.LinkFrame.CubeFrame.Restricts.isStable`, `Singularity.GaussPointOnLink.ofFiniteType`, `Singularity.LinkFrame.framePatchingSystemOf`, `Singularity.LinkFrame.framePatchingSystem`, `Singularity.LinkFrame.frameGaussPoints`, `Singularity.LinkFrame.CubeFrame.gaussPointOnLink`, `Singularity.LinkFrame.CubeFrame.controlsAt_trans`, `Singularity.KatoLogRefinement`, `Singularity.KatoChartNear`, `Singularity.LinkFrame.CubeControlBaseChange`, `Singularity.LinkFrame.frameVis_res` | partial |
| Proposition 11.3.3 | SG0V10110K | `Singularity.LinkFrame.FrameSystem.rationalRank_le_max` | proved |
| Proposition 11.3.6 | SG0V10110P | `Singularity.LinkFrame.FrameSystem.hasGlobalR` | proved |
| Proposition 11.4.1 | SG0V10110Q | `Singularity.LinkFrame.FrameSystem.localBoxAt_of_hasPropertyRAt`, `Singularity.LinkFrame.FrameSystem.chartsNearFibreAt_of_hasPropertyRAt` | proved |
| Proposition 12.1.2 | SG0V101202 | `Singularity.LinkFrame.exists_logRegular_model_of_trivialFrame` | proved |
| Theorem 12.1.3 | SG0V101203 | `Singularity.ToricResolutionOfLogRegular` | stated |
| Proposition 12.1.4 | SG0V101204 | `Singularity.HasGlobalRTrivialFrames.exists_isNormalizedBlowup_regular` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 12.2.1 | SG0V101205 | `Singularity.OneBlowup.ideal_conductorSheaf`, `Singularity.OneBlowup.le_comap_conductorSheaf_iff`, `Singularity.OneBlowup.mem_support_conductorSheaf_iff`, `Singularity.OneBlowup.exists_pow_le_conductorSheaf` | proved |
| Lemma 12.2.2 | SG0V101206 | `Singularity.IsNormalizedBlowup.exists_isBlowup_integralClosurePowSheaf` | proved |
| Lemma 12.2.4 | SG0V101207 | `Singularity.IsNormalization.isBlowup_comp_map` | proved |
| Lemma 12.2.5 | SG0V101208 | `Singularity.IsBlowup.of_mul` | proved |
| Proposition 12.2.6 | SG0V101209 | `Singularity.OneBlowup.exists_isStrongResolutionOfPair_of_isNormalizedBlowup` | proved |
| Theorem 12.3.1 | SG0V10120A | `Singularity.HasGlobalRTrivialFrames.oneBlowupMonomial` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 12.3.2 | SG0V10120B | `Singularity.IsBoundaryPair.exists_step_principalization` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 12.3.3 | SG0V100802 | `Singularity.existsUnique_span_prod_pow_of_isSncAt` | proved |
| Lemma 13.1.8 | SG0V101307 | `Singularity.Monomialization.IsRegularLocalChart.isRegularLocalRing`, `Singularity.Monomialization.IsRegularLocalChart.ringKrullDim_ring`, `Singularity.Monomialization.IsRegularLocalChart.isRegularSystemOfParameters`, `Singularity.Algebra.uniqueFactorizationMonoid_of_isRegularLocalRing`, `Singularity.Monomialization.isUnitIn_localRing_iff`, `Singularity.Monomialization.not_isUnitIn_localRing_iff`, `Singularity.Monomialization.IsRegularLocalChart.prime_z`, `Singularity.Monomialization.IsMonomialChart.not_associated_z`, `Singularity.Monomialization.isMonomial_of_mul_isMonomial`, `Singularity.Monomialization.IsMonomialChart.mul_prod_zpow_mem_ring_iff`, `Singularity.Monomialization.IsMonomialChart.mul_prod_zpow_div_prod_mem_ring_iff`, `Singularity.Monomialization.IsMonomialChart.absVal_mul_prod_zpow_eq_one_iff`, `Singularity.Monomialization.IsMonomialChart.isAdapted_mul_prod_zpow_iff` | proved |
| Proposition 13.1.9 | SG0V101308 | `Singularity.Monomialization.hasLM_of_isTranscendenceBasis` | proved |
| Proposition 13.1.10 | SG0V101309 | `Singularity.Monomialization.IsBigFieldConstants.hasIsometricEmbeddings`, `Singularity.Monomialization.invariants_fieldRange`, `Singularity.Charts.ValuedField.hasLM_iff_of_isometric` | proved |
| Theorem 13.1.11 | SG0V10130A | `Singularity.Monomialization.exists_monomialChart_of_hasLM` | proved |
| Corollary 13.1.12 | SG0V10130B | `Singularity.Monomialization.hasLocalUniformization_of_lmInDim` | proved |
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
| Corollary 13.4.4 | SG0V10130V | `Singularity.Monomialization.IsNormalForm.henselizationIn_gaussTower_eq` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 13.4.5 | SG0V10130W | `Singularity.Monomialization.lm_of_corank_eq_zero` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 13.5.1 | SG0V10130X | `Singularity.Monomialization.valuation_composite` | proved |
| Theorem 13.5.2 | SG0V10130Y | `Singularity.Monomialization.ReductionToRankOne` | stated |
| Corollary 13.5.3 | SG0V10130Z | `Singularity.Monomialization.localUniformization_of_lm` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 14.1.1 | SG0V101401 | `Singularity.Monomialization.IsBigFieldConstants.isAlgClosed`, `Singularity.Monomialization.IsBigFieldConstants.exists_limit_absVal`, `Singularity.Charts.absVal_C`, `Singularity.Monomialization.IsBigFieldConstants.exists_isometric_invariants` | proved |
| Lemma 14.1.2 | SG0V101402 | `Singularity.Monomialization.valuation_eq_one_of_isAlgebraic`, `Singularity.Monomialization.IsFunctionFieldIn.trdeg_ne_zero` | proved |
| Lemma 14.1.3 | SG0V101403 | `Singularity.Monomialization.exists_isAlgebraic_absVal_sub_lt` | proved |
| Proposition 14.1.4 | SG0V101404 | `Singularity.Monomialization.mem_henselizationIn_of_absVal_sub_lt`, `Singularity.Monomialization.mem_sup_adjoin_of_absVal_sub_lt`, `Singularity.Monomialization.exists_newton`, `Singularity.Monomialization.existsUnique_newton`, `Singularity.Monomialization.newton_mem_henselizationIn`, `Singularity.Monomialization.exists_isSeparable_valuation_sub_lt`, `Singularity.Monomialization.exists_isRoot_valuation_sub_pow_le`, `Singularity.Monomialization.gaussNorm_mul`, `Singularity.Monomialization.gaussIndex_mul`, `Singularity.Monomialization.gaussNorm_C_mul_prod`, `Singularity.Monomialization.gaussIndex_C_mul_prod`, `Singularity.Monomialization.valuation_eval_eq_gaussNorm`, `Singularity.Monomialization.inertiaField_of_isHenselian` | proved |
| Lemma 14.2.2 | SG0V101407 | `Singularity.Monomialization.IsTerminalPair.corank_add_one` | proved |
| Lemma 14.2.3 | SG0V101408 | `Singularity.Monomialization.IsTerminalPair.invariants` | proved |
| Lemma 14.2.4 | SG0V101409 | `Singularity.Monomialization.IsTerminalPair.exists_absVal_lt_one`, `Singularity.Monomialization.IsTerminalPair.exists_pow_mul_absVal_lt_one`, `Singularity.Monomialization.IsTerminalPair.zpow_mul` | proved |
| Lemma 14.3.4 | SG0V10140C | `Singularity.Monomialization.IsTerminalPair.exists_isState` | proved |
| Proposition 14.3.5 | SG0V10140D | `Singularity.Monomialization.hasLM_iff_hasLM_adjoinOne` | proved |
| Theorem 14.4.1 | SG0V10140E | `Singularity.Monomialization.lm_of_corankZero_oneVariable_terminal`, `Singularity.Monomialization.exists_hasLM_of_lmInDim` | proved |
| Corollary 14.4.2 | SG0V10140F | `Singularity.Monomialization.lm_and_exists_hasLM_of_oneVariable_terminal` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 14.4.3 | SG0V10140G | `Singularity.Monomialization.lmInDim_one`, `Singularity.Monomialization.exists_hasLM_of_trdeg_le_one` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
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
| Proposition 17.2.13 | SG0V10170W | `Singularity.Monomialization.exists_isMonomialChart_of_resolves` | proved |
| Corollary 17.2.14 | SG0V10170X | `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_two`, `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_three` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 17.3.1 | SG0V10170H | `Singularity.Monomialization.IsKrasnerPair.measure_comp_X_add_C_lt` | proved |
| Theorem 17.3.2 | SG0V10170J | `Singularity.Monomialization.resolvingChartsExist_of_statements` | proved |
| Proposition 17.3.4 | SG0V10170Y | `Singularity.Monomialization.exists_isResolvingChart_of_hasLM` | proved |
| Corollary 17.3.5 | SG0V10170Z | `Singularity.Monomialization.statementOIn_of_lmInDim_succ` | proved |
| Theorem 17.4.1 | SG0V10170K | `Singularity.Monomialization.oneVariableProperty_of_statementO_X` | proved |
| Corollary 17.4.2 | SG0V10170M | `Singularity.Monomialization.lm_and_exists_hasLM_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 17.5.1 | SG0V10170N | `Singularity.Monomialization.monomializationRatRank_of_perfect` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 17.5.2 | SG0V10170P | `Singularity.Monomialization.localUniformization_of_perfect`, `Singularity.Monomialization.localUniformization_of_perfect_of_reductionToRankOne` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 17.6.2 | SG0V10170R | `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one` | proved |
| Theorem 17.6.3 | SG0V10170S | `Singularity.Monomialization.monomializationRatRank_shift` | proved |
| Corollary 17.6.4 | SG0V10170T | `Singularity.Monomialization.monomializationRatRank_of_finiteType_over_perfect` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 18.2.3 | SG0V101803 | `Singularity.map_eq_C_of_perfectRing` | proved |
| Theorem 18.2.4 | SG0V101804 | `Singularity.IsPBasisSet.existsUnique_ringHom_mvPowerSeries` | proved |
| Corollary 18.2.6 | SG0V101806 | `Singularity.IsRingPBasis.taylor_comp`, `Singularity.HasseSchmidtMap.isIterative_of_isRingPBasis`, `Singularity.IsRingPBasis.coeff_single_taylor_eq_derivationBasis` | proved |
| Lemma 18.3.3 | SG0V101809 | `Singularity.HasseSchmidtMap.isIsometricAt_iff` | proved |
| Lemma 18.3.5 | SG0V10180B | `Singularity.HasseSchmidtMap.isApproxFlow_radius_iff` | proved |
| Proposition 18.3.6 | SG0V10180C | `Singularity.HasseSchmidtMap.IsIsometricAt.gaussNorm_eq`, `Singularity.HasseSchmidtMap.IsIsometricAt.gaussNorm_extendCoeffwise_eq`, `Singularity.HasseSchmidtMap.gaussNorm_sub_C_lt`, `Singularity.HasseSchmidtMap.IsIsometricAt.approxFlow_groupLaw_iff` | proved |
| Lemma 18.3.7 | SG0V10180D | `Singularity.HasseSchmidtMap.IsIsometricAt.approxFlow_iterate` | proved |
| Lemma 18.3.8 | SG0V10180E | `Singularity.IsApproximateFlow.frobeniusTwist` | proved |
| Proposition 18.4.1 | SG0V10180H | `Singularity.HasseSchmidtMap.leadingDerivation_ne_zero` | proved |
| Corollary 18.4.2 | SG0V10180J | `Singularity.IsApproximateFlow.leadingDerivation_spec` | proved |
| Proposition 18.4.4 | SG0V10170R | `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one` | proved |
| Proposition 18.4.5 | SG0V10180K | `Singularity.Monomialization.Divisorial.discrete_rankOne_thick_of_residueTrdeg_add_one_eq` | proved |
| Proposition 18.5.4 | SG0V10180N | `Singularity.HasseSchmidtMap.hasseSchmidt_extend_artinSchreier` | proved |
| Proposition 19.1.2 | SG0V101902 | `Singularity.ApproximateAdditiveFlowFFiniteInDim.perfect` | proved |
| Proposition 19.2.1 | SG0V101903 | `Singularity.approximateAdditiveFlowFFiniteInDim_one` | proved |
| Proposition 19.2.2 | SG0V101904 | `Singularity.rank_add_trdeg_eq_of_isAbsolutelyThick_of_discrete` | proved |
| Proposition 19.2.4 | SG0V101906 | `Singularity.defect_frobenius_of_isFunctionField` | proved |
| Theorem 19.2.5 | SG0V101907 | `Singularity.ApproximateAdditiveFlowOver.shift` | proved |
| Theorem 19.2.6 | SG0V101908 | `Singularity.RatFuncTranslation.eq_tameTranslation`, `Singularity.RatFuncTranslation.tameTranslation_eq_C_of_mem`, `Singularity.RatFuncTranslation.tameTranslation_isIterative_of_infDist`, `Singularity.RatFuncTranslation.derivation_tameTranslation`, `Singularity.RatFuncTranslation.tameTranslation_isApproximateAdditiveFlow_of_infDist` | proved |
| Proposition 19.2.9 | SG0V101909 | `Singularity.shape_of_rank_add_trdeg_lt` | proved |
| Proposition 19.3.1 | SG0V10190A | `Singularity.HasseSchmidtMap.radius_artinSchreierExtend`, `Singularity.HasseSchmidtMap.artinSchreierExtend_lt`, `Singularity.HasseSchmidtMap.artinSchreierExtend_almostAdditive`, `Singularity.HasseSchmidtMap.artinSchreierExtend_sharp`, `Singularity.HasseSchmidtMap.artinSchreierExtend_tendsto`, `Singularity.HasseSchmidtMap.artinSchreierExtend_polynomial`, `Singularity.HasseSchmidtMap.isIterative_artinSchreierExtend`, `Singularity.HasseSchmidtMap.isApproximateAdditiveFlow_artinSchreierExtend`, `Singularity.HasseSchmidtMap.orthogonal_of_one_lt`, `Singularity.HasseSchmidtMap.orthogonal_of_le_one`, `Singularity.HasseSchmidtMap.not_orthogonal_of_isImmediate` | proved |
| Proposition 19.3.2 | SG0V10190B | `Singularity.exists_isInitialFormPBasis`, `Singularity.valuation_sum_initialMonomial`, `Singularity.linearIndependent_initialMonomial`, `Singularity.exists_isPBasisSet_superset_initialForm`, `Singularity.exists_valuation_sub_sum_initialMonomial_lt`, `Singularity.exists_isOrthogonalPBasis_iff`, `Singularity.not_isOrthogonalPBasis_of_corank_pos` | proved |
| Proposition 19.3.3 | SG0V10190C | `Singularity.IsNearOrthogonalPBasis.taylor_bound`, `Singularity.IsAbsolutePBasis.exists_isNearOrthogonalPBasis`, `Singularity.IsNearOrthogonalPBasis.le_radius`, `Singularity.HasseSchmidtMap.radius_le_of_translation`, `Singularity.IsNearOrthogonalPBasis.isApproximateAdditiveFlow_iff` | proved |
| Lemma 20.1.3 | SG0V102003 | `Singularity.Charts.IsMonomialChart.isRegularLocalRing` | proved |
| Lemma 20.1.8 | SG0V102008 | `Singularity.Charts.IsRegularLocalChart.existsUnique_isCoordinateTranslation` | proved |
| Lemma 20.1.9 | SG0V102009 | `Singularity.Charts.IsCoordinateTranslation.isNormNonincreasingAt_iff` | proved |
| Proposition 20.2.2 | SG0V10200A | `Singularity.Charts.exists_algHom_absVal_eq` | proved |
| Proposition 20.2.4 | SG0V10200C | `Singularity.Charts.isLarge_model`, `Singularity.Charts.exists_isIsometric_of_isGaussTuple` | proved |
| Lemma 20.2.6 | SG0V10200E | `Singularity.Charts.hensClosure_le_henselization` | proved |
| Lemma 20.2.8 | SG0V10200G | `Singularity.Charts.IsTorusFlow.hasGroupLaw` | proved |
| Lemma 20.2.9 | SG0V10200H | `Singularity.Charts.isGaussTuple_of_isGenericFlow` | proved |
| Lemma 20.3.3 | SG0V10200M | `Singularity.Charts.IsStableAt.toricRefinement` | proved |
| Lemma 20.3.7 | SG0V10200P | `Singularity.Charts.map_algebraMap_eq_of_nearIdentity`, `Singularity.map_eq_C_of_perfectRing` | proved |
| Theorem 20.4.1 | SG0V10200Q | `Singularity.Charts.hasLMWith_gaussExtension` | proved |
| Proposition 20.4.2 | SG0V101308 | `Singularity.Monomialization.hasLM_of_isTranscendenceBasis` | proved |
| Proposition 20.4.3 | SG0V10200R | `Singularity.Charts.HasLMAtAllEmbeddings.image` | proved |
| Proposition 20.4.4 | SG0V10200S | `Singularity.Charts.corankZero_model_etale` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 20.4.5 | SG0V10200T | `Singularity.Charts.hasLMAtAllEmbeddings_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 20.4.7 | SG0V10200V | `Singularity.Charts.Chart.Dominates.logJacobian_mem`, `Singularity.Charts.Chart.Dominates.absVal_det_le_one`, `Singularity.Charts.Chart.Dominates.absVal_det_eq_one`, `Singularity.Charts.isFull_of_corank_eq_zero` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 21.1.3 | SG0V102103 | `Singularity.StableChartFFiniteInDim.perfect` | proved |
| Corollary 21.1.5 | SG0V102104 | `Singularity.Charts.radius_pos_of_stableChartOver` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 21.1.7 | SG0V102105 | `Singularity.Charts.IsGenericFlow.exists_extend` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 21.1.8 | SG0V102106 | `Singularity.Charts.IsNormNonincreasingAt.adjoinTuple` | proved |
| Proposition 21.2.1 | SG0V102107 | `Singularity.Charts.solution_of_torusFlows` | proved |
| Theorem 22.1.1 | SG0V10010M | `Singularity.resolution_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 22.1.3 | SG0V102201 | `Singularity.resolution_of_perfect_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 22.1.4 | SG0V102202 | `Singularity.resolution_of_finiteType_over_perfect` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 22.2.1 | SG0V102203 | `Singularity.logResolution_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 22.2.2 | SG0V102204 | `Singularity.monomialPrincipalization_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 22.2.3 | SG0V10010N | `Singularity.resolution_of_perfect` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 22.2.5 | SG0V102205 | `Singularity.localUniformization_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 22.3.1 | SG0V102206 | `Singularity.rankOneMonomializationRatRankOver_one` | proved |
| Proposition 22.3.2 | SG0V102207 | `Singularity.rankOneMonomializationRatRankOver_two` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 22.3.4 | SG0V102208 | `Singularity.Monomialization.lmInDim_two` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 22.3.5 | SG0V102209 | `Singularity.Monomialization.statementO_one` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Lemma 23.1.2 | SG0V102302 | `Singularity.IsSeparablyPlaced.comap`, `Singularity.IsSeparablyPlaced.trans`, `Singularity.mem_of_expansion` | proved |
| Proposition 23.1.3 | SG0V102303 | `Singularity.exists_model_over_subfield`, `Singularity.isVariety_of_isPullback_specOfSubfield` | proved |
| Theorem 23.1.4 | SG0V102304 | `Singularity.isVariety_baseChange_of_separable`, `Singularity.strongResolution_baseChange_of_separable` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 23.1.7 | SG0V102306 | `Singularity.sepHull_spec` | proved |
| Theorem 23.2.2 | SG0V10010P | `Singularity.resolution_of_FU_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 23.2.4 | SG0V102308 | `Singularity.pClosure_spec` | proved |
| Corollary 23.2.5 | SG0V102309 | `Singularity.isFU_iff_exists_pClosure` | proved |
| Proposition 23.2.6 | SG0V10230A | `Singularity.isFU_iff_sepHull_fFinite` | proved |
| Proposition 23.2.7 | SG0V10230B | `Singularity.isFU_of_fFinite`, `Singularity.isFU_of_algebraic`, `Singularity.isFU_of_separablyGenerated`, `Singularity.isFU_mvPolynomial`, `Singularity.isFU_of_essFiniteType_mvPolynomial` | proved |
| Proposition 23.2.9 | SG0V10230C | `Singularity.not_exists_finiteType_separablyPlaced` | proved |
| Proposition 23.2.10 | SG0V10230D | `Singularity.regularMap_baseChange` | proved |
| Proposition 23.3.2 | SG0V10230F | `Singularity.resolution_of_ownHull` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 23.3.3 | SG0V10230G | `Singularity.not_isFU_laurent` | proved |
| Proposition 23.3.5 | SG0V10230H | `Singularity.InfLaurent.not_descends_ellipticPair` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Theorem 23.3.7 | SG0V10230J | `Singularity.resolution_iff_ownHull_infinite` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 24.1.2 | SG00000018 | `Singularity.Examples.narasimhan` | proved |
| Theorem 24.2.2 | SG00000015 | `Singularity.residualOrderAlong_pointChart_le` | proved |
| Theorem 24.3.1 | SG0000001T | `Singularity.toric_resolution`, `Singularity.toric_resolution_regular`, `Singularity.toric_resolution_isLocallyProjective`, `Singularity.toric_resolution_isIso_regularLocus`, `Singularity.toric_resolution_isSncDivisor_boundary` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 24.4.2 | SG0V102403 | `Singularity.General.G11Arcs.arc_lift_iff` | proved |
| Theorem 24.5.2 | SG0000001K | `Singularity.deJongAlteration` | stated |
| Theorem 24.5.3 | SG0000001M | `Singularity.exists_regular_alteration_coprime` | stated |
| Theorem 24.5.4 | SG0000001N | `Singularity.exists_regular_p_alteration` | stated |
| Theorem 24.6.1 | SG0000001G | `Singularity.localUniformization_inseparable` | stated |
| Theorem 24.6.2 | SG0000001E | `Singularity.localUniformization_abhyankar` | stated |
| Proposition 24.7.1 | SG0V102404 | `Singularity.ZariskiReduction.exists_finset_isRegularModel_chart` | proved |
| Theorem 24.7.3 | SG0000001F | `Singularity.localUniformization_three` | stated |
| Corollary 25.1.1 | SG0V102501 | `Singularity.regularCompactification_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Corollary 25.1.2 | SG0V102502 | `Singularity.smoothProjectiveModel_of_statements`, `Singularity.smoothCompactification_of_statements` | [proved from named hypotheses](#v10-app-d-named-hypotheses) |
| Proposition 25.2.5 | SG0V102505 | `Singularity.InfLaurent.not_isFFiniteField_of_isSeparablyPlaced_hull`, `Singularity.InfLaurent.isOwnHull_sepHull_hull`, `Singularity.InfLaurent.not_isFFiniteField_sepHull_hull`, `Singularity.InfLaurent.not_subset_pClosure_hull` | proved |

**Table D.1.2 (the states by chapter).**

| Chapter | Results | proved | proved from named hypotheses | partial | stated | missing |
|---|---|---|---|---|---|---|
| 1 | 18 | 6 | 4 | 2 | 6 | 0 |
| 2 | 4 | 3 | 0 | 1 | 0 | 0 |
| 3 | 22 | 21 | 0 | 0 | 1 | 0 |
| 4 | 22 | 13 | 5 | 2 | 2 | 0 |
| 5 | 15 | 15 | 0 | 0 | 0 | 0 |
| 6 | 27 | 13 | 1 | 9 | 4 | 0 |
| 7 | 24 | 21 | 0 | 1 | 2 | 0 |
| 8 | 13 | 9 | 3 | 1 | 0 | 0 |
| 9 | 18 | 12 | 5 | 1 | 0 | 0 |
| 10 | 14 | 14 | 0 | 0 | 0 | 0 |
| 11 | 11 | 8 | 1 | 2 | 0 | 0 |
| 12 | 11 | 7 | 3 | 0 | 1 | 0 |
| 13 | 23 | 18 | 3 | 0 | 2 | 0 |
| 14 | 12 | 10 | 2 | 0 | 0 | 0 |
| 15 | 16 | 16 | 0 | 0 | 0 | 0 |
| 16 | 12 | 12 | 0 | 0 | 0 | 0 |
| 17 | 23 | 18 | 5 | 0 | 0 | 0 |
| 18 | 13 | 13 | 0 | 0 | 0 | 0 |
| 19 | 10 | 10 | 0 | 0 | 0 | 0 |
| 20 | 16 | 13 | 3 | 0 | 0 | 0 |
| 21 | 5 | 3 | 2 | 0 | 0 | 0 |
| 22 | 11 | 1 | 10 | 0 | 0 | 0 |
| 23 | 15 | 10 | 5 | 0 | 0 | 0 |
| 24 | 11 | 4 | 1 | 0 | 6 | 0 |
| 25 | 3 | 1 | 2 | 0 | 0 | 0 |
| all | 369 | 271 | 55 | 19 | 24 | 0 |

[]{#v10-app-d-named-hypotheses}**Table D.1.3 (named hypotheses).**

| Result | Hypotheses |
|---|---|
| Theorem 1.1.6 | A.1.19 |
| Theorem 1.6.4 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Corollary 1.6.5 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Theorem 1.6.6 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3, A.6.3 |
| Theorem 4.4.4 | Theorem 4.5.3 |
| Corollary 4.5.4 | Theorem 4.5.3 |
| Corollary 4.5.5 | Theorem 4.5.3 |
| Theorem 4.7.3 | Theorem 4.5.3 |
| Proposition 4.7.5 | Theorem 4.5.3 |
| Proposition 6.2.11 | Proposition 6.1.9, A.2.3 |
| Proposition 8.2.2 | A.2.3 |
| Theorem 8.5.1 | Statement P (open), Theorem 12.3.1 |
| Corollary 8.5.2 | A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Proposition 9.3.3 | Proposition 9.1.2 |
| Proposition 9.3.5 | A.3.2, Proposition 9.1.2 |
| Proposition 9.3.7 | Proposition 9.1.2, A.3.2 |
| Proposition 9.3.8 | A.3.2, Proposition 9.1.2 |
| Proposition 9.4.2 | A.3.2 |
| Theorem 11.2.4 | Statement P (open) |
| Proposition 12.1.4 | Theorem 12.1.3 |
| Theorem 12.3.1 | A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Lemma 12.3.2 | A.3.2, Proposition 9.1.2 |
| Corollary 13.4.4 | Theorem 13.4.3 |
| Theorem 13.4.5 | Theorem 13.4.3 |
| Corollary 13.5.3 | Theorem 13.5.2 |
| Corollary 14.4.2 | Theorem 13.4.3 |
| Corollary 14.4.3 | Theorem 13.4.3 |
| Corollary 17.2.14 | A.7.1, A.7.2, A.7.3 |
| Corollary 17.4.2 | Theorem 13.4.3 |
| Theorem 17.5.1 | Theorem 13.4.3 |
| Corollary 17.5.2 | Theorem 13.4.3, Theorem 13.5.2 |
| Corollary 17.6.4 | Theorem 13.4.3 |
| Proposition 20.4.4 | Theorem 13.4.3 |
| Proposition 20.4.5 | Theorem 13.4.3 |
| Proposition 20.4.7 | Theorem 13.4.3 |
| Corollary 21.1.5 | Statement C (open) |
| Lemma 21.1.7 | Proposition 20.2.4 |
| Theorem 22.1.1 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Theorem 22.1.3 | Statement 16.5.6 (open), Statement 16.6.4 (open), Statement 17.2.9 (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3, Theorem 13.4.3 |
| Theorem 22.1.4 | Statement 16.5.6 (open), Statement 16.6.4 (open), Statement 17.2.9 (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3, Theorem 13.4.3 |
| Corollary 22.2.1 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Corollary 22.2.2 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Corollary 22.2.3 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Corollary 22.2.5 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3 |
| Proposition 22.3.2 | A.7.1, A.7.2 |
| Proposition 22.3.4 | A.7.1, A.7.2, Theorem 13.4.3 |
| Corollary 22.3.5 | A.7.1, A.7.2, Theorem 13.4.3 |
| Theorem 23.1.4 | A.6.3 |
| Theorem 23.2.2 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3, A.6.3 |
| Proposition 23.3.2 | A.6.3 |
| Proposition 23.3.5 | A.6.8, A.6.9 |
| Theorem 23.3.7 | A.6.3 |
| Theorem 24.3.1 | Corollary 6.5.4 |
| Corollary 25.1.1 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3, A.2.7 |
| Corollary 25.1.2 | Statement M (open), Statement F (open), Statement C (open), Statement P (open), Question 8.4.3 (open), A.3.2, Proposition 9.1.2, Theorem 12.1.3, A.2.7 |
