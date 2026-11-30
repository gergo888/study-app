"use client";

import { useQueryClient } from "@tanstack/react-query";
import { useState } from "react";
import Modal from "react-bootstrap/Modal";

import { ErrorAlert } from "@/components/common/ui";
import { api } from "@/lib/api";
import { useToast } from "@/lib/toast";
import type { Material } from "@/lib/types";

/** Change a study material's title and description; its slug (address, content folder) stays. */
export function RenameMaterialModal({ material, show, onHide }: { material: Material; show: boolean; onHide: () => void }) {
  const qc = useQueryClient();
  const toast = useToast();
  const [title, setTitle] = useState(material.title);
  const [description, setDescription] = useState(material.description);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<unknown>(null);

  const reset = () => {
    setTitle(material.title);
    setDescription(material.description);
    setError(null);
  };
  const changed = title.trim() !== material.title || description.trim() !== material.description;

  const save = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api<Material>(`/materials/${material.slug}/`, { method: "PATCH", body: { title: title.trim(), description: description.trim() } });
      await qc.invalidateQueries(); // the title shows in the sidebar, lists, calendar, chapter pages…
      toast("Study material renamed", "success");
      onHide();
    } catch (err) {
      setError(err);
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal show={show} onHide={onHide} onShow={reset} centered>
      <form onSubmit={save}>
        <Modal.Header closeButton>
          <Modal.Title as="h2" className="h5">
            Rename study material
          </Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <ErrorAlert error={error} />
          <label htmlFor="material-title" className="form-label small fw-semibold">
            Title
          </label>
          <input
            id="material-title"
            className="form-control mb-3"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            maxLength={200}
            required
            autoFocus
          />
          <label htmlFor="material-description" className="form-label small fw-semibold">
            Description
          </label>
          <textarea
            id="material-description"
            className="form-control"
            rows={3}
            maxLength={2000}
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />
          <p className="small text-secondary mt-3 mb-0">
            The new title shows everywhere in the app. The material&apos;s address (<code>/materials/{material.slug}</code>) and its
            content folder stay the same, so links and progress are not affected.
          </p>
        </Modal.Body>
        <Modal.Footer>
          <button type="button" className="btn btn-light" onClick={onHide} disabled={busy}>
            Cancel
          </button>
          <button type="submit" className="btn btn-primary" disabled={busy || !title.trim() || !changed}>
            Save
          </button>
        </Modal.Footer>
      </form>
    </Modal>
  );
}
